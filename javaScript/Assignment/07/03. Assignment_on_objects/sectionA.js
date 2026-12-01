// Create an object named book with three properties: title, author, and pages.

let book={
    title:"Don't Believe Everything You Think",
    author:"Joseph Nguyen",
    pages: 250
}

// Create an object that stores a string, a number, and a boolean value.

let studentDetails={
    name:"Unnatiii",
    rollNo: 98,
    isStudent: true
}

// Create an object named person that contains a string, a number, a boolean, an array, and a nested object.

let person={
    name:"Aashiish",
    contact: 8874165297,
    isOnline: true,
    platforms:["Insta","LinkdIn","FaceBook"],
    address:{
        state:"Uttar Pradesh",
        city:"Lucknow",
        pincode:226010,
    }
}

// Create an object that includes all six types of values: string, number, boolean, array, nested object, and a method.

let employee={
    name:"Aashiish",
    empId:1090,
    isOnline:true,
    skills:["Python","Java Script"],
    company:{
        name:"Wipro",
        state:"Karnataka",
        city:"Bangaluru"
    },
    greet:function(){
        return `Hola I am ${this.name} and I work in ${this.company.name}.`
    }

}

// Write an object named student that has a method returning a greeting message using the student’s name.

let student={
    name:"Aashiish",
    greet:function(){
        return `Hola ${this.name}`
    }
}

console.log(student.greet())