(function(){var input=document.getElementById('find'),rows=document.getElementById('entries').getElementsByTagName('li'),n=document.getElementById('total');
function filter(){var count=0,q=input.value.toLowerCase().split(/\s+/),i,j,t,yes;
for(i=0;i<rows.length;i++){t=(rows[i].textContent||rows[i].innerText||'').toLowerCase();yes=true;for(j=0;j<q.length;j++){if(t.indexOf(q[j])<0){yes=false;break;}} rows[i].style.display=yes?'block':'none'; if(yes){count++;}}
n.innerHTML=count+' / '+rows.length;}
input.onkeyup=filter;input.oninput=filter;input.onchange=filter;filter();}());
