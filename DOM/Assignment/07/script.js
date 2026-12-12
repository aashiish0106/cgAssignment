let display=document.getElementById("display")

let inc=document.getElementById("inc")

let dec=document.getElementById("dec")

let reset=document.getElementById("reset")

let count=0

inc.addEventListener("click",increase)
dec.addEventListener("click",decrease)
reset.addEventListener("click",zero)

function increase(){
    count+=1
    display.innerHTML=`${count}`
    display.style.color="green"
}

function decrease(){
    count-=1
    display.innerHTML=`${count}`
    display.style.color="red"
}

function zero(){
    count=0
    display.innerHTML=`${count}`
    display.style.color="black"
}
