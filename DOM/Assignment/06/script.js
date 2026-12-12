let box=document.getElementById("box")

document.addEventListener("keydown",randomColor)

function randomColor(e){
    if(e.key==" "){
        box.style.backgroundColor=color()
    }
}

// function color(){
//     const r = Math.floor(Math.random() * 256);
//     const g = Math.floor(Math.random() * 256);
//     const b = Math.floor(Math.random() * 256);
//     return `rgb(${r}, ${g}, ${b})`;
// }

                                        
function color(){
    let r=Math.floor(Math.random()*256)
    let g=Math.floor(Math.random()*256)
    let b=Math.floor(Math.random()*256)

    return `rgb(${r},${g},${b})`
}