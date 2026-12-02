// Convert these three variables into one object: name = "Rahul", age = 20, city = "Delhi".

let details={

}
details.name="Rahul"
details.age=20
details.city="Delhi"

console.log(details)

// Create one object to store details of a product (name, price, and availability).

let productDetails={

}

productDetails.name="Nothing 3A"
productDetails.price=29000
productDetails.availability=true

console.log(productDetails)

// Explain in one or two lines why using an object is better than using many separate variables.

//It organizes the code 
//And it is easy to use 

// Create objects for a student and a book. Show how related data is grouped together.

let book={
    title:"Don't Believe Everything You Think",
    author:"Joseph Nguyen",
    pages: 250
}

let studentDetails={
    name:"Unnatiii",
    rollNo: 98,
    isStudent: true
}

// Given five separate variables about a car, convert them into a single well-structured object.

let model = "BMW";
let price = 10000000;
let color = "Blue";
let manufacture = "Japan";
let year = 2026; // Optional 5th variable

const car = {
  model,
  price,
  color,
  manufacture,
  year
};

console.log(car);
// Output: { model: 'BMW', price: 10000000, color: 'Blue', manufacture: 'Japan', year: 2026 }
