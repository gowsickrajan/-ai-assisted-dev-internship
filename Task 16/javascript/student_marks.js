"use strict";

const readline = require("node:readline");

const PASS_MARK = 35;
const MIN_MARK = 0;
const MAX_MARK = 100;
const SUBJECT_COUNT = 3;

/**
 * Validate that the student name is not empty or whitespace-only.
 * @param {string} rawName
 * @returns {string}
 */
function validateName(rawName) {
  const name = rawName.trim();
  if (!name) {
    throw new Error("Error: Student name cannot be empty.");
  }
  return name;
}

/**
 * Convert raw text into a finite number between 0 and 100 inclusive.
 * @param {string} rawMark
 * @param {number} subjectNumber
 * @returns {number}
 */
function validateMark(rawMark, subjectNumber) {
  const cleaned = rawMark.trim();
  if (cleaned === "") {
    throw new Error(
      `Error: Missing input for Subject ${subjectNumber}. Please enter a mark between 0 and 100.`
    );
  }

  // Reject hex/binary/octal literals or trailing garbage that Number()/parseFloat() might accept.
  const validDecimalPattern = /^[+-]?(\d+(\.\d*)?|\.\d+)$/;
  if (!validDecimalPattern.test(cleaned)) {
    throw new Error(
      `Error: Invalid text input for Subject ${subjectNumber}. Please enter a valid number.`
    );
  }

  const mark = Number(cleaned);
  if (!Number.isFinite(mark)) {
    throw new Error(
      `Error: Invalid text input for Subject ${subjectNumber}. Please enter a valid number.`
    );
  }

  if (mark < MIN_MARK || mark > MAX_MARK) {
    throw new Error(
      `Error: Marks for Subject ${subjectNumber} must be between 0 and 100.`
    );
  }

  return mark;
}

/**
 * Calculate total, average, and PASS/FAIL status for an array of marks.
 * @param {number[]} marks
 * @returns {{ total: number, average: number, status: string }}
 */
function calculateSummary(marks) {
  const total = marks.reduce((sum, mark) => sum + mark, 0);
  const average = total / marks.length;
  const status = marks.every((mark) => mark >= PASS_MARK) ? "PASS" : "FAIL";
  return { total, average, status };
}

/**
 * Create a buffered line reader that works cleanly for both interactive TTYs and piped stdin.
 */
function createLineReader() {
  const rl = readline.createInterface({
    input: process.stdin,
    crlfDelay: Infinity,
  });

  const lineQueue = [];
  const waitingResolvers = [];
  let isClosed = false;

  rl.on("line", (line) => {
    if (waitingResolvers.length > 0) {
      const resolve = waitingResolvers.shift();
      resolve({ value: line, eof: false });
    } else {
      lineQueue.push(line);
    }
  });

  rl.on("close", () => {
    isClosed = true;
    while (waitingResolvers.length > 0) {
      const resolve = waitingResolvers.shift();
      resolve({ value: null, eof: true });
    }
  });

  function readInput(prompt, missingMessage) {
    process.stdout.write(prompt);
    if (lineQueue.length > 0) {
      return Promise.resolve(lineQueue.shift());
    }
    if (isClosed) {
      process.stdout.write("\n");
      return Promise.reject(new Error(missingMessage));
    }
    return new Promise((resolve, reject) => {
      waitingResolvers.push(({ value, eof }) => {
        if (eof) {
          process.stdout.write("\n");
          reject(new Error(missingMessage));
        } else {
          resolve(value);
        }
      });
    });
  }

  function close() {
    rl.close();
  }

  return { readInput, close };
}

async function main() {
  const reader = createLineReader();
  try {
    const rawName = await reader.readInput(
      "Enter student name: ",
      "Error: Missing input for student name."
    );
    const studentName = validateName(rawName);

    const marks = [];
    for (let subjectNumber = 1; subjectNumber <= SUBJECT_COUNT; subjectNumber += 1) {
      const rawMark = await reader.readInput(
        `Enter marks for Subject ${subjectNumber} (0-100): `,
        `Error: Missing input for Subject ${subjectNumber}.`
      );
      marks.push(validateMark(rawMark, subjectNumber));
    }

    const { total, average, status } = calculateSummary(marks);

    console.log("\n--- Student Marks Report ---");
    console.log(`Student: ${studentName}`);
    console.log(`Marks: ${marks.map((mark) => mark.toFixed(2)).join(", ")}`);
    console.log(`Total: ${total.toFixed(2)}`);
    console.log(`Average: ${average.toFixed(2)}`);
    console.log(`Result: ${status}`);
    process.exitCode = 0;
  } catch (error) {
    console.log(error.message);
    process.exitCode = 1;
  } finally {
    reader.close();
  }
}

if (require.main === module) {
  main();
}

module.exports = {
  validateName,
  validateMark,
  calculateSummary,
};
