document
.getElementById("predict-form")
.addEventListener("submit",function(e){

e.preventDefault();

fetch("/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({

company:document.getElementById("company").value,

name:document.getElementById("name").value,

year:document.getElementById("year").value,

fuel_type:document.getElementById("fuel").value,

kms_driven:document.getElementById("kms").value

})

})

.then(res=>res.json())

.then(data=>{

document.getElementById("result").innerHTML=

"Predicted Price : "+(data.price*2.7).toLocaleString()+"ُ EGP";

});

});