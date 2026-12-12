let themeMode=document.getElementById("themeMode")
let body=document.getElementById("body")
themeMode.addEventListener("click",changeMode)

let modeValue=0

function changeMode(){
    if(modeValue==0){
        themeMode.innerHTML="Dark"
        body.style.backgroundColor="black"
        modeValue=1
        
    }else{
        themeMode.innerHTML="Light"
        body.style.backgroundColor="White"
        modeValue=0
    }
    
}