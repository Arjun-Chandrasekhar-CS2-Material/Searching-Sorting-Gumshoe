import java.io.FileWriter;
import java.io.File;
import java.io.IOException;
import java.util.Random;
import java.util.Arrays;

public class TestMysteryMethods
{
    private static String OUTPUT_FILE_NAME = "comparisons.csv";

    public static void main(String[] args) {
        if(args[0].equalsIgnoreCase("Random"))
        {
            int arraySize;

            try 
            {
                arraySize = Integer.parseInt(args[1]);
                if (arraySize <= 0)
                {
                    throw new NumberFormatException();
                }
            } 
            catch (NumberFormatException e) 
            {
                System.out.println("Error: Array size must be a positive integer.");
                return;
            }

            // generates a random int[] of the desired size
            int[] numbers = new Random().ints(arraySize, -100, 101).toArray();

            // picks a potential search key
            // each method takes a search key as input but not all of them use the search key
            int key;
            Random random = new Random();
            if (random.nextBoolean()) 
            {
                // half the time we pick a random value from the array
                key = numbers[random.nextInt(numbers.length)];
            } 
            else 
            {
                // the other half of the time we pick a random value
                key = random.nextInt(201) - 100; // Random integer between -100 and 100
            }
            
            // decide which mystery method to call
            // randomly pick an number between 1 and 5 (inclusive)
            int method = random.nextInt(5) + 1;
            
            // Run the appropriate method and store the resulting comparisons used by that method
            int comparisons;
            if (method == 1) 
            {
                comparisons = MysteryMethods.mysteryMethod1(numbers, key);
            } 
            else if (method == 2) 
            {
                comparisons = MysteryMethods.mysteryMethod2(numbers, key);
            } 
            else if (method == 3) 
            {
                comparisons = MysteryMethods.mysteryMethod3(numbers, key);
            } 
            else if (method == 4) 
            {
                comparisons = MysteryMethods.mysteryMethod4(numbers, key);
            } 
            else // method == 5
            {
                comparisons = MysteryMethods.mysteryMethod5(numbers, key);
            }

            // Create a boolean flag to check if the comparisons file already exists
            boolean firstTime = true;
            if(new File(OUTPUT_FILE_NAME).isFile())
            {
                firstTime = false;
            }


            // write to the data file the number of int comparisons used by our mystery method
            // We use a try/catch block just in case there is an error opening or writing to the file
            try 
            {
                FileWriter writer = new FileWriter(OUTPUT_FILE_NAME, true);
                // If this is our first time writing to the file, add a header line
                if(firstTime)
                {
                    writer.append("Method, Number of Elements, Comparisons\n");
                }
                writer.append(method + ", " + numbers.length + ", " + comparisons + "\n");
                System.out.println("Results written to comparisons.csv");
                writer.close();
            } 
            catch (IOException e)
            {
                System.out.println("Error writing to file: " + e.getMessage());
            }
        }
        else
        {
            // TODO: you should add code to create cleverly chosen inputs that will help you identify the methods
            // The code above provides a template for how to call the methods and write data to file
            
        }
    }
}