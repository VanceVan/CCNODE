function check_part_a
%CHECK_PART_A Exercise loaders, gap isolation, MAT compatibility, and driver.
% Team #: TODO
% Authors: TODO
% Syntax: check_part_a
% Inputs: none; uses deterministic SYNTHETIC ABP [mmHg] at 125 Hz and numeric
%   text fixtures in a temporary directory. No patient recordings required.
% Outputs: assertions and console sanity checks; no repository data artifacts.
% Assumptions: MATLAB with course toolkit on disk; fixtures are temporary.
% Example: addpath('tests'); check_part_a
root = fileparts(fileparts(mfilename('fullpath')));
addpath(fullfile(root,'src'), fullfile(root,'Materials'), ...
    fullfile(root,'vendor','PhysioToolkit','2analyze'), ...
    fullfile(root,'vendor','PhysioToolkit','3estimate'));
fixture_dir = tempname;
mkdir(fixture_dir);
cleanup = onCleanup(@() restore(fixture_dir));
t = (0:1/125:180)';
phase = mod(t,1);
pressure = 80 + 45 * (phase/0.12).*exp(1-phase/0.12);
pressure(t >= 60 & t < 61) = -32768;
keep = ~(t >= 120 & t < 130);
writematrix([t(keep),pressure(keep)],fullfile(fixture_dir,'s00020ABP.txt'),'Delimiter','tab');
[time, ABP] = load_abp(fullfile(fixture_dir,'s00020ABP.txt'));
assert(nnz(isnan(ABP)) == 125);
[tw,pw] = load_abp(fullfile(fixture_dir,'s00020ABP.txt'),20,30);
assert(tw(1)==20 && tw(end)==30 && iscolumn(pw));
numeric_path = fullfile(fixture_dir,'s00020n.txt');
write_text(numeric_path, sprintf('"HR"\t"CO"\t"Time"\t"ABP Mean"\n"bpm"\t"L/min"\t"min"\t"mmHg"\n60\t5\t0\t95\n60\tNaN\t1\t95\n60\t6\t2\t95\n60\t0\t3\t95\n'));
num = load_numerics(numeric_path);
[tt,co,name] = get_tco(num);
assert(isequal(tt,[0;120]) && isequal(co,[5;6]) && name=="CO");
assert(find_numeric_variable(num,"abp_mean")==4);
assert_error(@() find_numeric_variable(num,"Absent"),'CO:MissingVariable');
csv_path = fullfile(fixture_dir,'alternate.csv');
write_text(csv_path,sprintf('Elapsed,TCO,HR\ns,mL/min,bpm\n00:00:10,5000,60\n00:01:10,,60\n00:02:10,6000,60\n'));
[tt,co] = get_tco(load_numerics(csv_path));
assert(isequal(tt,[10;130]) && isequal(co,[5;6]));
space_path = fullfile(fixture_dir,'space.txt');
write_text(space_path,sprintf('Time HR CO\n[sec] [bpm] [L/min]\n10 60 5\n20 60 -32768\n30 60 6\n'));
[tt,co] = get_tco(load_numerics(space_path));
assert(isequal(tt,[10;30]) && isequal(co,[5;6]));
out = run_abp_analysis(time,ABP,fullfile(fixture_dir,'cache'));
assert(numel(out)==3 && all([out.status]=="Processed"));
for s = 1:numel(out)
    assert(all(abs(diff(out(s).time)-1/125)<1e-5));
    assert(size(out(s).feat,1)==numel(out(s).t_on)-1);
    assert(isequal(size(out(s).beatq),[size(out(s).feat,1),10]));
    assert(all(out(s).feat(:,7)/125 < 1.1)); % No phantom long beat across gaps.
end
saved = load(fullfile(fixture_dir,'cache','segment_0001.mat'));
assert(all(isfield(saved,{'time','ABP','t_on','feat','beatq'})));
[x1,t1] = estimateCO_v3(saved.t_on,saved.feat,saved.beatq,5,0);
[x2,t2] = estimateCO_v2(fullfile(fixture_dir,'cache','segment_0001.mat'),5,0);
assert(~isempty(x1) && isequal(x1,x2) && isequal(t1,t2));
short = run_abp_analysis((0:99)'/125,ones(100,1)*80);
assert(startsWith(short.status,"Skipped") && isempty(short.feat));
flat = run_abp_analysis((0:1999)'/125,ones(2000,1)*80);
assert(startsWith(flat.status,"Skipped") && isempty(flat.feat));
assert(isempty(run_abp_analysis((0:99)'/125,nan(100,1))));
assert_error(@() run_abp_analysis([0;0],[80;90]),'CO:AnalysisInput');
% Problem 1: 20 pulses from 10 s stay inside segment 1 (0-60 s); a start at
% 50 s cannot fit 20 pulses before the 60 s invalid run, so it moves to segment 2.
[fig,info] = plot_abp_beats(out,10,20,'fixture','');
assert(isgraphics(fig,'figure') && info.segment==1 && info.start_s>=10 && info.end_s<60);
assert(info.last_beat-info.first_beat==19 && info.n_flagged==nnz(out(1).beatq(info.first_beat:info.last_beat,1)));
close(fig);
[fig,info] = plot_abp_beats(out,50,20,'fixture','');
assert(info.segment==2 && info.start_s>61); close(fig);
assert_error(@() plot_abp_beats(out,179,20,'fixture',''),'CO:PulsesUnavailable');
assert_error(@() run_co_estimation(out,5,0),'CO:NotImplemented');
assert_error(@() calibrate_c2([],[],[],[]),'CO:NotImplemented');
assert_error(@() plot_co_panels([],[],[],[],[],'fixture',fixture_dir),'CO:NotImplemented');
config = struct('patient_id','s00020','data_folder','.', ...
    'analysis_window_s',[0 180],'beat_start_hours',[10 11], ...
    'number_of_beats',20,'estimator_id',5,'filter_order',0, ...
    'RUN_PROBLEM_1',false,'RUN_PROBLEM_3',false,'VERBOSE',false,'USE_CACHE',true);
fprintf('\nSYNTHETIC FIXTURE ONLY: patient workflow sanity output\n');
first = run_patient20(fixture_dir,config);
assert(~first.summary.cache_used && strcmp(first.summary.status,'completed'));
assert(strcmp(get(0,'Diary'),'off')); % Cleanup must not remain in base workspace.
second = run_patient20(fixture_dir,config);
assert(second.summary.cache_used && isequaln(first.out,second.out));
assert(first.summary.hr_sanity.pairs>0);
assert(abs(first.summary.hr_sanity.median_absolute_difference_bpm)<0.1);
assert(abs(first.summary.total_seconds_skipped-11)<1e-6);
assert(isfile(fullfile(first.log_folder,'segments.csv')));
assert(isfile(fullfile(first.log_folder,'run_summary.json')));
% A settings change invalidates cache even when the source file is untouched.
config.analysis_window_s = [0 150];
third = run_patient20(fixture_dir,config);
assert(~third.summary.cache_used);
% A changed source size must invalidate the previous cache.
fid = fopen(fullfile(fixture_dir,'s00020ABP.txt'),'a');
fprintf(fid,'181\t80\n'); fclose(fid);
fourth = run_patient20(fixture_dir,config);
assert(~fourth.summary.cache_used);
config.RUN_PROBLEM_3 = true; % Problem 3 is still an outline: exercises the failure path.
assert_error(@() run_patient20(fixture_dir,config),'CO:NotImplemented');
assert(strcmp(get(0,'Diary'),'off'));
logs = dir(fullfile(fixture_dir,'logs','*','run_summary.json'));
failed = false;
for i = 1:numel(logs)
    saved_summary = jsondecode(fileread(fullfile(logs(i).folder,logs(i).name)));
    failed = failed || strcmp(saved_summary.status,'failed');
end
assert(failed); % Errors still retain partial Part A metrics.
config.RUN_PROBLEM_3 = false;
config.data_folder = 'missing_data';
assert_error(@() run_patient20(fixture_dir,config),'CO:MissingFile');
% Log-folder failure must not break analysis.
blocker = fullfile(fixture_dir,'blocked_root');
write_text(blocker,'not a folder');
unavailable = start_run_log(blocker,config);
assert(isempty(unavailable.folder));
finish_run_log(unavailable,struct('status','completed'),table(),gobjects(0));
% Figure serialization and cleanup, independent of unfinished problem plots.
log = start_run_log(fixture_dir,config);
state = RunLogState(log);
fig = figure('Visible','off','Name','synthetic_HR_check');
plot([0 1],[60 60]); xlabel('Time (s)'); ylabel('HR (bpm)');
state.summary.status = 'completed'; state.finish();
assert(numel(state.summary.figure_files)==2);
assert(isfile(fullfile(log.folder,state.summary.figure_files{1})));
assert(isfile(fullfile(log.folder,state.summary.figure_files{2})));
close(fig);
fprintf('PASS: Part A, cache invalidation, HR matching, log cleanup, and figure export.\n');
end

function write_text(path, text)
fid = fopen(path,'w');
assert(fid >= 0);
close_file = onCleanup(@() fclose(fid));
fprintf(fid,'%s',text);
end

function assert_error(action, identifier)
try
    action();
catch exception
    assert(strcmp(exception.identifier,identifier), 'Unexpected error: %s', exception.message);
    return
end
error('CO:TestFailure','Expected error %s was not raised.', identifier);
end

function restore(folder)
% Only remove this test's uniquely allocated temporary fixture directory.
if isfolder(folder), rmdir(folder,'s'); end
end
