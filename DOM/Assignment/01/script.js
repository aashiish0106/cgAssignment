let display=document.getElementById("display")

let btn=document.getElementById("btn")

btn.addEventListener("click",change)

function change(){
    display.innerHTML="Button Clicked"
}