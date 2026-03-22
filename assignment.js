//js session 
// ================= VARIABLES =================

let name = "Kalyani";
let age = 21;
const college = "Engineering College";

console.log(name);
console.log(age);
console.log(college);



// ================= DATATYPES =================

let number = 10;
let text = "Hello";
let booleanValue = true;
let emptyValue = null;
let notDefined;

console.log(typeof number);
console.log(typeof text);
console.log(typeof booleanValue);
console.log(typeof emptyValue);
console.log(typeof notDefined);



// ================= LOOPS =================

// For Loop
for(let i = 1; i <= 5; i++){
    console.log("For Loop:", i);
}


// While Loop
let i = 1;

while(i <= 5){
    console.log("While Loop:", i);
    i++;
}


// Do While Loop
let j = 1;

do{
    console.log("Do While Loop:", j);
    j++;
}
while(j <= 5);


// For Of Loop
let numbers = [10,20,30];

for(let num of numbers){
    console.log("For Of:", num);
}


// For In Loop
let studentObj = {name:"Kalyani", age:21};

for(let key in studentObj){
    console.log(key, studentObj[key]);
}




// ================= FUNCTIONS =================

// Simple Function
function greet(){
    console.log("Hello Welcome");
}

greet();


// Function with Parameters
function add(a,b){
    console.log(a+b);
}

add(10,20);


// Function with Return
function multiply(a,b){
    return a*b;
}

console.log(multiply(5,6));


// Arrow Function
const square = (x) => {
    return x*x;
}

console.log(square(4));


// Anonymous Function
let sayHello = function(){
    console.log("Hello User");
}

sayHello();


// Callback Function
function processUser(callback){
    callback("Kalyani");
}

function displayName(name){
    console.log("Hello", name);
}

processUser(displayName);




// ================= ARRAYS =================

let arr = [10,20,30,40];

console.log(arr);
console.log(arr.length);

arr.push(50);
arr.pop();

arr.shift();
arr.unshift(5);

let arr2 = [60,70];

let combined = arr.concat(arr2);

console.log(combined);

arr.sort();
arr.reverse();

console.log(arr);




// ================= OBJECT =================

let student = {

    name: "Kalyani",
    age: 21,

    display: function(){
        console.log(this.name);
        console.log(this.age);
    }

};

student.display();

console.log(student.name);
console.log(student["age"]);




// ================= DOM AND EVENT HANDLING =================

// This will run only if code is executed in browser

if (typeof document !== "undefined") {

    let btn = document.getElementById("btn");

    if(btn){
        btn.addEventListener("click", function(){
            console.log("Button Clicked");
        });
    }

}




// ================= PROMISES =================

let promiseExample = new Promise(function(resolve, reject){

    let success = true;

    if(success){
        resolve("Task Completed");
    }
    else{
        reject("Task Failed");
    }

});

promiseExample
.then(result => console.log(result))
.catch(error => console.log(error));




// ================= ASYNC AND AWAIT =================

function fetchData(){

    return new Promise(resolve => {

        setTimeout(() => {
            resolve("Data Received");
        },2000);

    });

}

async function getData(){

    let data = await fetchData();

    console.log(data);

}

getData();




// ================= EVENT LOOP =================

console.log("Start");

setTimeout(() => {
    console.log("Timeout");
},0);

console.log("End");