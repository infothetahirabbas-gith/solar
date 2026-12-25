
function num(id){var v=parseFloat(document.getElementById(id).value);return isNaN(v)?null:v;}
function money(v){return '$'+v.toLocaleString('en-US',{maximumFractionDigits:0});}
function show(id,html){document.getElementById(id).innerHTML=html;}
function savingsCalc(e){e.preventDefault();var bill=num('bill'),rate=num('rate'),size=num('size'),prod=num('prod'),cost=num('cost'),batt=num('batt')||0;
 if([bill,rate,size,prod,cost].some(function(v){return v===null||v<0})||rate===0){show('savingsResult','<p>Please enter valid positive numbers in every required field.</p>');return;}
 var annualKwh=size*prod,usageKwh=bill*12/rate,offset=Math.min(annualKwh,usageKwh),annualSave=offset*rate,total=cost+batt;
 var payback=annualSave>0?total/annualSave:null;
 show('savingsResult','<p>Estimated annual production: <strong>'+Math.round(annualKwh).toLocaleString()+' kWh</strong></p><p>Estimated bill offset: <strong>'+Math.round(offset/usageKwh*100)+'%</strong> of current usage</p><p>Estimated annual savings: <strong>'+money(annualSave)+'</strong></p><p>Simple payback estimate: <strong>'+(payback?payback.toFixed(1)+' years':'not available')+'</strong></p><p class="meta">Estimate only, based entirely on your inputs. Actual results vary by location, tariff, shading, export rules and equipment. This is not a guarantee of savings.</p>');}
function panelCalc(e){e.preventDefault();var use=num('dailyUse'),watt=num('panelWatt'),sun=num('sunHours'),loss=num('lossPct');
 if([use,watt,sun,loss].some(function(v){return v===null||v<0})||watt===0||sun===0||loss>=100){show('panelResult','<p>Please enter valid numbers, with losses under 100 percent.</p>');return;}
 var perPanel=watt*sun*(1-loss/100)/1000,count=Math.ceil(use/perPanel);
 show('panelResult','<p>Estimated energy per panel per day: <strong>'+perPanel.toFixed(2)+' kWh</strong></p><p>Panels needed for your daily use: <strong>'+count+'</strong> (about '+(count*watt/1000).toFixed(2)+' kW total)</p><p class="meta">Estimate only. Seasonal sun, shading and roof layout change the real number.</p>');}
function batteryCalc(e){e.preventDefault();var load=num('bLoad'),days=num('bDays'),dod=num('bDod'),eff=num('bEff');
 if([load,days,dod,eff].some(function(v){return v===null||v<=0})||dod>100||eff>100){show('batteryResult','<p>Please enter valid positive numbers, with percentages at or under 100.</p>');return;}
 var kwh=load*days/(dod/100)/(eff/100);
 show('batteryResult','<p>Recommended nameplate battery capacity: <strong>'+kwh.toFixed(1)+' kWh</strong></p><p class="meta">Estimate only. Check inverter power ratings and manufacturer limits before buying.</p>');}
function loadCalc(e){e.preventDefault();var total=0,rows=document.querySelectorAll('.load-row'),valid=true;
 rows.forEach(function(r){var w=parseFloat(r.querySelector('.lw').value),h=parseFloat(r.querySelector('.lh').value),q=parseFloat(r.querySelector('.lq').value);
  if([w,h,q].some(function(v){return isNaN(v)||v<0})){valid=false;return;} total+=w*h*q;});
 if(!valid){show('loadResult','<p>Please use valid numbers in every row, or enter 0 for unused rows.</p>');return;}
 show('loadResult','<p>Total daily load: <strong>'+Math.round(total).toLocaleString()+' Wh</strong> ('+(total/1000).toFixed(2)+' kWh per day)</p><p class="meta">Use this figure in the panel count and battery sizer tools.</p>');}
function tiltCalc(e){e.preventDefault();var lat=num('lat');
 if(lat===null||lat<-90||lat>90){show('tiltResult','<p>Please enter a latitude between -90 and 90.</p>');return;}
 var a=Math.abs(lat),hemi=lat>=0?'south':'north';
 show('tiltResult','<p>Year-round starting tilt: <strong>about '+Math.round(a)+' degrees</strong>, facing '+hemi+'.</p><p>Winter-leaning: about '+Math.round(Math.min(a+15,75))+' degrees. Summer-leaning: about '+Math.max(Math.round(a-15),0)+' degrees.</p><p class="meta">A starting point only. Roof pitch, snow, wind load and local code decide the final mounting angle.</p>');}
