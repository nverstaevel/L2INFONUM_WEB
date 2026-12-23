// CM4: variables, functions, map. Guess each line before you look at the console.
const city = "Toulouse";        // cannot change
let total = 0;                  // can change
total = total + 3;
const years = [2024, 2025];                       // array
const book = { title: "Emma", pages: 400 };       // object
console.log(city, total);
console.log(years[0], years.length);
console.log(book.title, book.pages);

const double = x => x * 2;
const hello = name => "Hello " + name;
const area = (w, h) => w * h;
console.log(double(21));
console.log(hello("Ana"));
console.log(area(3, 4));

const history = [
  { year: 2024, value: 94.14 },
  { year: 2025, value: 94.98 }
];
console.log(history.map(p => p.year));
console.log(history.map(p => p.value));

const books = [{ title: "Emma", pages: 400 }, { title: "Dune", pages: 600 }];
console.log(books.length);
console.log(books[1].title);
console.log(books.map(b => b.pages / 100));
console.log(books[0].page);     // the trap: undefined, and no error
