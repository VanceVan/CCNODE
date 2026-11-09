function [fig, info] = plot_abp_beats(out, t0_s, n_beats, patient_id, figure_folder)
%PLOT_ABP_BEATS Annotated ABP pulses with detected features (Problem 1).
% Team #: TODO
% Authors: TODO (Part B: Vance VanVolkenburgh)
% Syntax: [fig,info] = plot_abp_beats(out,t0_s,n_beats,patient_id,figure_folder)
% Inputs: out - RUN_ABP_ANALYSIS struct array (time, ABP, t_on, feat, beatq);
%   t0_s - scalar requested start [record seconds], e.g. 10*3600;
%   n_beats - positive integer number of complete pulses (20);
%   patient_id - char/string label; figure_folder - char/string folder for a
%   vector PDF copy ('' skips it). PNG/FIG copies are made by the run log.
% Outputs: fig - figure handle (left open so RUN_PATIENT20 exports it);
%   info - struct: segment, first_beat, last_beat (feature rows), requested_s,
%   start_s, end_s [record seconds], n_flagged, flagged_beats (1..n_beats).
% Method: reproduces Sun et al. (2009) Fig. 1. A pulse is onset k to onset
%   k+1 of one segment, so n_beats pulses need n_beats+1 onsets in ONE
%   continuous segment; pulses never bridge a recording gap. Feature row k of
%   feat/beatq describes pulse k. Column use (abpfeature, local indices):
%   1/2 systolic time/pressure, 3/4 diastolic time/pressure,
%   9 end of systole by 0.3*sqrt(RR) heuristic, 11 end of systole by the
%   first minimum-slope method. Local index i -> record seconds = time(i).
% Assumptions: start is the first onset at/after t0_s. If that segment cannot
%   supply n_beats pulses, or t0_s lies in a gap, the next segment that can
%   is used and a warning plus the title state the actual start. Beats that
%   jSQI flags (beatq col 1 = 1) are shaded and counted, never dropped.
% Example: fig = plot_abp_beats(out,10*3600,20,'s00020','figures');
validateattributes(t0_s,{'numeric'},{'scalar','real','finite','nonnegative'});
validateattributes(n_beats,{'numeric'},{'scalar','integer','positive'});
if nargin < 4 || isempty(patient_id), patient_id = 'patient'; end
if nargin < 5, figure_folder = ''; end
patient_id = char(patient_id);
figure_folder = char(figure_folder);

%% 1. Locate n_beats complete pulses starting at the first onset >= t0_s
[s, k] = find_start(out, t0_s, n_beats);
seg = out(s);
beats = (k:k+n_beats-1)';            % feature/quality rows = pulse numbers
onsets = seg.t_on(k:k+n_beats);      % n_beats+1 local onset indices
start_s = seg.time(onsets(1));
end_s = seg.time(onsets(end));
if start_s - t0_s > 2
    warning('CO:PulseStartShifted', ['Requested %.2f h (%.1f s), but the first %d ' ...
        'complete pulses in one continuous segment start at %.1f s (segment %d).'], ...
        t0_s/3600, t0_s, n_beats, start_s, s);
end

%% 2. Samples and feature markers for these pulses (local -> record seconds)
rows = onsets(1):onsets(end);
F = seg.feat(beats,:);
n = numel(seg.ABP);
idx = @(c) min(max(round(F(:,c)),1),n);   % clamp feature indices to segment
t_sys = seg.time(idx(1));  p_sys = F(:,2);
t_dia = seg.time(idx(3));  p_dia = F(:,4);
i_es1 = idx(9);  i_es2 = idx(11);
flagged = logical(seg.beatq(beats,1));
info = struct('segment',s,'first_beat',k,'last_beat',k+n_beats-1, ...
    'requested_s',t0_s,'start_s',start_s,'end_s',end_s, ...
    'n_flagged',nnz(flagged),'flagged_beats',find(flagged)');
if info.n_flagged > 0
    warning('CO:FlaggedPulses','%d of %d plotted pulses are flagged by jSQI (shaded).', ...
        info.n_flagged, n_beats);
end

%% 3. Plot waveform, quality shading and feature markers
fig = figure('Color','w','Position',[100 100 1100 450],'Name',sprintf('%s_ABP_%05.2fh_%d_beats',patient_id,t0_s/3600,n_beats));
ax = axes('Parent',fig); hold(ax,'on'); box(ax,'on'); grid(ax,'on');
try, handles = gobjects(0); catch, handles = []; end  % mixed patch/line handles
labels = {};
y_lo = min(seg.ABP(rows)); y_hi = max(seg.ABP(rows)); pad = 0.08*max(y_hi-y_lo,1);
ylims = [y_lo-pad, y_hi+pad];
for b = find(flagged)'
    x0 = seg.time(onsets(b)); x1 = seg.time(onsets(b+1));
    h_bad = patch(ax,[x0 x1 x1 x0],ylims([1 1 2 2]),[1 0.85 0.85], ...
        'EdgeColor','none');
end
if info.n_flagged > 0, handles(end+1) = h_bad; labels{end+1} = 'jSQI-flagged pulse'; end
handles(end+1) = plot(ax,seg.time(rows),seg.ABP(rows),'-','Color',[0.2 0.2 0.2],'LineWidth',1);
labels{end+1} = 'ABP waveform';
handles(end+1) = plot(ax,seg.time(onsets),seg.ABP(onsets),'*','Color',[0 0.45 0.74],'MarkerSize',8);
labels{end+1} = 'Beat onset (wabp)';
handles(end+1) = plot(ax,t_sys,p_sys,'^','Color',[0.85 0.33 0.10],'MarkerFaceColor',[0.85 0.33 0.10],'MarkerSize',5);
labels{end+1} = 'Systolic peak';
handles(end+1) = plot(ax,t_dia,p_dia,'v','Color',[0.47 0.67 0.19],'MarkerFaceColor',[0.47 0.67 0.19],'MarkerSize',5);
labels{end+1} = 'Diastolic trough';
handles(end+1) = plot(ax,seg.time(i_es1),seg.ABP(i_es1),'x','Color',[0.49 0.18 0.56],'MarkerSize',9,'LineWidth',1.5);
labels{end+1} = 'End of systole, 0.3\surd(RR)';
handles(end+1) = plot(ax,seg.time(i_es2),seg.ABP(i_es2),'o','Color',[0.93 0.69 0.13],'MarkerSize',7,'LineWidth',1.5);
labels{end+1} = 'End of systole, min. slope';

%% 4. Labels, legend and title (Sun et al. Fig. 1 omits axis labels)
xlim(ax,[start_s end_s]); ylim(ax,ylims);
xlabel(ax,'Time since record start (s)');
ylabel(ax,'ABP (mmHg)');
try, ax.XAxis.Exponent = 0; catch, end  % MATLAB: show full seconds, no x10^4
legend(ax,handles,labels,'Location','eastoutside');
title(ax,{sprintf('Patient %s: %d ABP pulses, requested start %.2f h (%.0f s)', ...
        patient_id,n_beats,t0_s/3600,t0_s), ...
    sprintf('Actual %.2f-%.2f s; segment %d, pulses %d-%d; %d flagged by jSQI', ...
        start_s,end_s,s,info.first_beat,info.last_beat,info.n_flagged)}, ...
    'Interpreter','none');  % patient IDs may contain underscores
set(fig,'UserData',info);
hold(ax,'off');

%% 5. Optional vector PDF for slides (PNG/FIG are saved by the run log)
if ~isempty(figure_folder)
    try
        if ~isfolder(figure_folder), mkdir(figure_folder); end
        pdf = fullfile(figure_folder,sprintf('%s_ABP_%05.2fh_%dbeats.pdf', ...
            patient_id,t0_s/3600,n_beats));
        if exist('exportgraphics','file') == 2 || exist('exportgraphics','builtin') == 5
            exportgraphics(fig,pdf,'ContentType','vector');
        else
            print(fig,pdf,'-dpdf');
        end
    catch exception
        warning('CO:FigureSave','Could not save PDF: %s',exception.message);
    end
end
end

function [s, k] = find_start(out, t0_s, n_beats)
% First segment with an onset >= t0_s followed by n_beats complete pulses.
% Returns segment index s and first pulse (onset/feature row) k.
for s = 1:numel(out)
    if isempty(out(s).t_on) || isempty(out(s).feat), continue; end
    t_on_s = out(s).time(out(s).t_on);
    k = find(t_on_s >= t0_s, 1);
    if isempty(k), continue; end
    % Pulse k+n_beats-1 must have a feature row (feat has B-1 rows).
    if k + n_beats - 1 <= size(out(s).feat,1), return; end
end
error('CO:PulsesUnavailable', ...
    'No continuous segment has %d complete pulses at or after %.1f s.', n_beats, t0_s);
end
