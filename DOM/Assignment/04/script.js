// Assignment 4 — Live Character Counter
// Create a text input and show how many characters the user has typed. Update the count live while typing. If length > 40, make the count red using .style.


let textCount=document.getElementById("textCount")

let type=document.getElementById("type")

let txtValue=0

type.addEventListener("input",count)

function count(){
    txtValue=type.value.length
    if(txtValue<40){
        textCount.style.color="black"
    }
    if(txtValue>40){
        textCount.style.color="Red"
    }
    insertCount()
}

function insertCount(){
    textCount.innerHTML=`${txtValue}`
}








