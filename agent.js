const args = process.argv.slice(2);
const task = args[0] || "No task provided";

console.log(`Agent processed task: ${task}`);
console.log("Status: Success");
