import java.io.FileWriter;
import java.io.File;
import java.io.IOException;
import java.util.Random;
import java.util.Arrays;

public class TestMysteryMethods
{
    public static void main(String[] args) {
        if (args.length < 2) {
            System.out.println("Error: Invalid input. Usage: <method> <array size>");
            return;
        }

        String method = args[0];
        int arraySize;

        try {
            arraySize = Integer.parseInt(args[1]);
            if (arraySize <= 0) throw new NumberFormatException();
        } catch (NumberFormatException e) {
            System.out.println("Error: Array size must be a positive integer.");
            return;
        }

        // generates a random int[] of the desired size
        int[] numbers = new Random().ints(arraySize, -100, 101).toArray();

        // picks a potential search key
        int key;
        Random random = new Random();
        if (random.nextBoolean()) {
            // half the time we pick a random value from the array
            key = numbers[random.nextInt(numbers.length)];
        } else {
            // the other half of the time we pick a random value
            key = random.nextInt(201) - 100; // Random integer between -100 and 100
        }
        
        // decide which mystery method to call
        // each method takes a search key as input but not all of them use the search key
        int comparisons;
        if (method.equals("Mystery1")) {
            comparisons = MysteryMethods.mysteryMethod1(numbers, key);
        } else if (method.equals("Mystery2")) {
            comparisons = MysteryMethods.mysteryMethod2(numbers, key);
        } else if (method.equals("Mystery3")) {
            comparisons = MysteryMethods.mysteryMethod3(numbers, key);
        } else if (method.equals("Mystery4")) {
            comparisons = MysteryMethods.mysteryMethod4(numbers, key);
        } else if (method.equals("Mystery5")) {
            comparisons = MysteryMethods.mysteryMethod5(numbers, key);
        } else {
            System.out.println("Error: Unknown method. Valid methods are LinearSearch, BinarySearch, InsertionSort, MergeSort, QuickSort.");
            return;
        }

        boolean firstTime = true;
        if(new File("comparisons.csv").isFile())
        {
            firstTime = false;
        }


        // write to the data file the number of int comparisons used by our mystery method
        try (FileWriter writer = new FileWriter("comparisons.csv", true)) {
            if(firstTime)
            {
                writer.append("Method, Number of Elements, Comparisons\n");
            }
            writer.append(method).append(", ").append(String.valueOf(numbers.length)).append(", ").append(String.valueOf(comparisons)).append("\n");
            System.out.println("Results written to comparisons.csv");
        } catch (IOException e) {
            System.out.println("Error writing to file: " + e.getMessage());
        }
    }
}