// How do you update a specific value inside an existing JavaScript array?
//Ans- I will just assign that elements's index a new value

// Given var marks = [80, 75, 90];, what code would you write to change the second element (75) to 95?
let marks = [80, 75, 90];
marks[1]=95
console.log(marks)

// After executing the update from the previous question, what will console.log(marks); output?
//[80, 95, 90]

// True or False: You need to use a special built-in method like update() to change an array element's value.
//False

// Can you update a value at an index that is currently outside the bounds of the array? What happens if you assign a value to a much higher index?

let num = [80, 75, 90];
num[100]=95
console.log(num)


// [ 80, 75, 90, <97 empty items>, 95 ]
//it will create empty elements