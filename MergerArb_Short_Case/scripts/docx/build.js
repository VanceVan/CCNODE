const fs=require('fs');
const {Document,Packer,Paragraph,TextRun,Table,TableRow,TableCell,WidthType,ShadingType,BorderStyle,AlignmentType,LevelFormat,HeadingLevel}=require('docx');
const [,,inp,out,ptStr,marStr]=process.argv;
const B=JSON.parse(fs.readFileSync(inp,'utf8'));
const PT=parseFloat(ptStr||'10'), SZ=Math.round(PT*2), MAR=Math.round(parseFloat(marStr||'0.75')*1440);
const W=12240-2*MAR, NAVY='1F3A5F', GREY='5B6470', FONT='Arial';
const runs=(rs,extra={})=>rs.map(r=>new TextRun({text:r.t,bold:r.b||extra.bold,italics:r.i,font:FONT,size:extra.size||SZ,color:extra.color}));
const children=[];
const tw=[[0.52,0.14,0.14,0.20],[0.40,0.16,0.11,0.15,0.18]]; let ti=0;
for(const b of B){
  if(b.kind==='title') children.push(new Paragraph({children:runs(b.runs,{bold:true,size:Math.round(SZ*1.55)}),spacing:{after:40}}));
  else if(b.kind==='sub') children.push(new Paragraph({children:runs(b.runs,{size:SZ-3,color:GREY}),spacing:{after:120},border:{bottom:{style:BorderStyle.SINGLE,size:12,color:NAVY,space:4}}}));
  else if(b.kind==='h2') children.push(new Paragraph({heading:HeadingLevel.HEADING_1,children:runs(b.runs),border:{bottom:{style:BorderStyle.SINGLE,size:4,color:'C9D1DC',space:2}}}));
  else if(b.kind==='h3') children.push(new Paragraph({heading:HeadingLevel.HEADING_2,children:runs(b.runs)}));
  else if(b.kind==='box'){const bd={style:BorderStyle.SINGLE,size:8,color:NAVY,space:5};
    children.push(new Paragraph({children:runs(b.runs),shading:{type:ShadingType.CLEAR,fill:'F6F8FB',color:'auto'},border:{top:bd,bottom:bd,left:bd,right:bd},spacing:{before:60,after:140},indent:{left:110,right:110}}));}
  else if(b.kind==='p'||b.kind==='tag') children.push(new Paragraph({children:runs(b.runs,b.kind==='tag'?{size:SZ-3,color:GREY}:{}),spacing:{before:b.kind==='p'?60:0,after:60},keepNext:b.kind==='p'}));
  else if(b.kind==='src') children.push(new Paragraph({children:runs(b.runs,{size:SZ-5,color:GREY}),spacing:{before:120}}));
  else if(b.kind==='li') children.push(new Paragraph({children:runs(b.runs),numbering:{reference:b.ordered?'num':'bul',level:b.level},spacing:{after:40}}));
  else if(b.kind==='table'){
    const fr=tw[ti++]; const cw=fr.map(f=>Math.round(f*W)); cw[cw.length-1]=W-cw.slice(0,-1).reduce((a,c)=>a+c,0);
    const line={style:BorderStyle.SINGLE,size:4,color:'DDE2E8'}, none={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
    const rows=b.rows.map(r=>new TableRow({cantSplit:true,tableHeader:r.cells[0].th,children:r.cells.map((c,j)=>new TableCell({
      width:{size:cw[j],type:WidthType.DXA},
      shading:c.th?{type:ShadingType.CLEAR,fill:NAVY,color:'auto'}:(r.hl?{type:ShadingType.CLEAR,fill:'EEF3F9',color:'auto'}:undefined),
      margins:{top:30,bottom:30,left:80,right:80},
      borders:{top:none,left:none,right:none,bottom:line},
      children:[new Paragraph({alignment:c.right?AlignmentType.RIGHT:AlignmentType.LEFT,children:runs(c.runs,{size:SZ-1,bold:c.th||r.hl,color:c.th?'FFFFFF':undefined})})]}))}));
    children.push(new Table({width:{size:W,type:WidthType.DXA},columnWidths:cw,rows}));
    children.push(new Paragraph({children:[],spacing:{after:60}}));
  }
}
const lvl=(fmt,text,i)=>({level:i,format:fmt,text,alignment:AlignmentType.LEFT,style:{paragraph:{indent:{left:300+i*300,hanging:220}},run:{font:FONT,size:SZ}}});
const doc=new Document({
  creator:'BILL short case',title:'BILL Short Case',
  styles:{default:{document:{run:{font:FONT,size:SZ}},
    heading1:{run:{font:FONT,size:SZ+3,bold:true,color:NAVY},paragraph:{spacing:{before:200,after:80},keepNext:true}},
    heading2:{run:{font:FONT,size:SZ,bold:true},paragraph:{spacing:{before:120,after:40},keepNext:true}}},
    paragraphStyles:[]},
  numbering:{config:[{reference:'bul',levels:[lvl(LevelFormat.BULLET,'•',0),lvl(LevelFormat.BULLET,'◦',1)]},
                     {reference:'num',levels:[lvl(LevelFormat.DECIMAL,'%1.',0),lvl(LevelFormat.BULLET,'◦',1)]}]},
  sections:[{properties:{page:{size:{width:12240,height:15840},margin:{top:MAR,bottom:MAR,left:MAR,right:MAR}}},children}]});
Packer.toBuffer(doc).then(buf=>fs.writeFileSync(out,buf));
