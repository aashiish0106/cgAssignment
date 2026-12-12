let display=document.getElementById("display")

let btn=document.getElementById("btn")

btn.addEventListener("click",change)

isFirst=true

function change(){
    if(isFirst==true){
        display.innerHTML="GoodBye"
        display.style.color="Red"
    }else{
        display.innerHTML="Hola"
        display.style.color="black"
    }

    isFirst=!isFirst
    
}