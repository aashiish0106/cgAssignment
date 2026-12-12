let submitBtn=document.getElementById("submitBtn")

let labelName=document.getElementById("labelName")
let inputField=document.getElementById("inputField")

let form=document.getElementById("form")

let afterSumbit=document.getElementById("afterSumbit")

let inputValue

form.addEventListener("submit",submitHandle)

function submitHandle(e){
    e.preventDefault()
    inputValue=inputField.value
    afterSumbit.innerHTML=`ThankYou ${inputValue}`
    inputField.value=""

}










