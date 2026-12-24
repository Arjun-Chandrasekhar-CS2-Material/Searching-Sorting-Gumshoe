# Searching and Sorting Gumshoe

In this project you will play the role of detective. There is a compiled class file called `MysteryMethods.class` which implements five mystery methods. Each mystery method implements a searching/sorting algorithm that you have studied and implemented. But since it is a compiled class file, you can't look at the human-readable source code to figure out which method is which. Instead, you will have to write a separate file that runs the methods, records the runtimes, analyzes the runtimes, and identifies the mystery methods based on the runtimes.

Here is the [project writeup](https://docs.google.com/document/d/1OqUCk_tINFs_VPANI1IAoSuezP334s9fPXjOHaG1RnQ/edit?usp=sharing)

## Code to Write

You will be designing your own test cases in `TestMysteryMethods.java`. You will be writing code to run each of the mystery methods on carefully chosen inputs that will help uncover the identity of each method. See the writeup for more details.

## Running your Java code

You won't be using `gradle` to run the code; you'll just run it the old-fashioned way. First compile it:

```
javac TestMysteryMethods.java
```

Then run your code

```
java TestMysteryMethods
```

The project writeup has more details on the two different modes you can use to run the code. The code will write data about the runtime of each method to the file `comparisons.csv`.

## Running the Python scripts

There are three `python` scripts that will create plots of the runtimes for each of the mystery methods. You can run them as follows:

```
python plot_results_by_case.py
```

```
python plot_results_by_method.py
```

```
python plot_predicted_runtime.py <method> <case> <runtime>
```

The last script takes 3 command line arguments that tell it which method you want to analyze, which case you want to analyze, and what predicted theoretical runtime you want to compare the actual runtime against. See the writeup for more details on how to run this script.

## Saving your work

Changes to files in a GitHub codespace are saved within that codespace automatically, but they are not saved to your repository automatically. You will only be able to see the changes in the codespace itself and not within the associated repository, but codespaces eventually get deleted after being inactive for too long. To save your work permanently, you need to commit and push your changes using command line `git` commands. This will present a bit of a technical hurdle, but hopefully you will become used to it in time.

```
git add *
git commit -m "Updated code"
git push
```

If these three commands do not all succeed, then your code is not in the repository yet. If any of these commands give errors indicating that the code cannot be added, committed, or pushed, then let me know so that I can help.

## Saving and viewing the runtime plots

I have created a special script for using git commands to save and push the PDF files containing the runtime plots. Run it as follows:

```
bash push-pdfs.bash
```

Unfortunately you cannot view the PDFs in Github Codespaces. You will have to go back to the original repository and refresh the page to view each of the various plots.
