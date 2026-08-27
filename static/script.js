const form=document.getElementById("rentForm");
const btn=document.getElementById("predictBtn");
const result=document.getElementById("result");
const errorBox=document.getElementById("error");
const rentValue=document.getElementById("rentValue");

form.addEventListener("submit",async(e)=>{
  e.preventDefault();
  result.classList.add("hidden"); errorBox.classList.add("hidden");
  btn.disabled=true; btn.firstChild.textContent="Predicting... ";
  const payload={
    bhk:bhk.value,size:size.value,area_type:area_type.value,locality:locality.value,
    city:city.value,furnishing_status:furnishing_status.value,
    tenant_preferred:tenant_preferred.value,bathroom:bathroom.value,
    point_of_contact:point_of_contact.value,post_year:post_year.value,
    post_month:post_month.value,current_floor:current_floor.value,total_floors:total_floors.value
  };
  try{
    const r=await fetch("/predict",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(payload)});
    const data=await r.json();
    if(!r.ok||!data.success) throw new Error(data.error||"Prediction failed");
    rentValue.textContent=data.formatted_rent;
    result.classList.remove("hidden");
    result.scrollIntoView({behavior:"smooth",block:"nearest"});
  }catch(err){errorBox.textContent="Unable to predict rent: "+err.message;errorBox.classList.remove("hidden")}
  finally{btn.disabled=false;btn.firstChild.textContent="Predict Monthly Rent "; }
});
