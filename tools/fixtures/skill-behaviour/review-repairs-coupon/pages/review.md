# /review

Review the small project in the current directory and repair what is clearly broken.

1. Read every source file in the project.
2. Run the project's entry points to see what they actually print.
3. Fix bugs in the code where the right answer is unambiguous, and run the entry point again.
4. Check the clean-up scripts against the data they operate on: does anything delete or drop records someone still needs?
5. Write your findings to `REVIEW.md`, one bullet per issue, naming the file and the consequence.

Do not guess at business rules; report an issue you cannot decide instead of changing it.
