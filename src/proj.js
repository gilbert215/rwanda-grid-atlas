// Committed projects, REG power plan December 2024, table 6. Hydro is counted at 60% of capacity, the rest at 95%.
const PROJ=[
 {id:'nyab',n:'Nyabarongo II hydro',mw:43.5,when:'2027',add:[{n:'Nyabarongo II',t:'R',i:43.5,a:26.1,b:'RL'}]},
 {id:'small',n:'Rukarara VI and ten small hydros',mw:29.6,when:'2025 to 2028',add:[{n:'Rukarara VI',t:'H',i:9.76,a:5.9,b:'RK'},{n:'Ten small hydros',t:'H',i:19.87,a:11.9,b:'NH'}]},
 {id:'solar',n:'Two solar plants',mw:200,when:'2027 and 2028',add:[{n:'Nyabarongo II solar',t:'S',i:100,a:0,b:'SHH'},{n:'Rwanda Solar Park',t:'S',i:100,a:0,b:'BUH'}]},
 {id:'gas',n:'Kivu methane extensions',mw:37,when:'no date',add:[{n:'KivuWatt phase 2',t:'M',i:9,a:8.6,b:'KB'},{n:'Shema Power phase 2',t:'M',i:28,a:26.6,b:'SP'}]},
 {id:'imp',n:'Additional imports',mw:30,when:'no date',add:[{n:'Additional imports',t:'I',i:30,a:28.5,b:'MI'}]},
 {id:'rus',n:'Rusizi III share',mw:68,when:'2031',add:[{n:'Rusizi III share',t:'X',i:68,a:40.8,b:'MR'}]}];
if(typeof module!=='undefined')module.exports={PROJ};
