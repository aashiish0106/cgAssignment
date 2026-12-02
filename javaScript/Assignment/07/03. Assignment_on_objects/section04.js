// Access and print the name and age of a student object using dot notation.

let student={
    name:"Unnatiii",
    age:"18",
    "school Name":"kv",
    isPassed:true
}

console.log(student.name)
console.log(student.age)


// Access a property that has a space in its key using bracket notation.

console.log(student["school Name"])

// Store a property name in a variable and access its value using that variable.

let passStatus="isPassed"

console.log(student[passStatus])

// Create an object with five properties and print all values using both dot and bracket notation.

let product={
    name:"phone",
    model:"Iphone 17 Pro",
    price:1,
    availability:false,
    warranty:true

}

console.log(product.name)
console.log(product.model)
console.log(product.price)
console.log(product.availability)
console.log(product.warranty)

console.log(product["name"])
console.log(product["model"])
console.log(product["price"])
console.log(product["availability"])
console.log(product["warranty"])

// Write code that correctly accesses a property when the key is stored in a variable (show both correct and incorrect ways).

let productName="name"
console.log(product[productName])


// console.log(product["productName"])//incorrect name