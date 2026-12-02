// Create a student object using object literal syntax.

let student={
    name:"Unna"
}

// Create an empty object using new Object() and add three properties to it.

let product=new Object()

product.name="Pen"
product.brand="Pentonic"
product.price=20

console.log(product)

// Create a constructor function named Car that accepts brand and model, then create two car objects using it.

function Car(brand, model) {
  this.brand = brand;
  this.model = model;
}

const car1 = new Car("Toyota", "Camry");
const car2 = new Car("Honda", "Civic");   

// Create the same employee data once using object literal and once using a constructor function.

// let employee= new Object()

// employee.name="Aashii"
// employee.id="1090"

// console.log(employee)

function employee(name,id){
    this.name=name,
    this.id=id
}

const emp1=new employee("Aashiish",1090)
const emp2=new employee("Unna",96)

console.log(emp1)
console.log(emp2)

// Create three student objects using a constructor function and store them in an array.

function studentDetails(name,roll,isPass){
    this.name=name,
    this.roll=roll,
    this.isPass=isPass
}

student1 = new studentDetails("Aashii",1090,true)
student2 = new studentDetails("Unna",24,true)
student3 = new studentDetails("Muuu",106,true)

studentData=[student1,student2,student3]

console.log(studentData)
