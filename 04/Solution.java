import java.io.IOException;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.List;

public class Solution {
    private static final Path PATH_INPUT = Path.of("04/input.txt");

    public static void main(String[] args) {
        System.out.printf("Part1: %d%n", solve_part_1());
        System.out.printf("Part2: %d%n", solve_part_2());
    }

    static int solve_part_1() {
        List<String> codes;
        try {
            codes = Files.readAllLines(PATH_INPUT);
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
        return codes.parallelStream()
                .mapToInt(ReprintCalculator::calculateNumberOfRequiredInstructions)
                .sum();
    }

    static int solve_part_2() {
        String code;
        try {
            code = Files.readString(PATH_INPUT).replace("\n", "");
        } catch (IOException e) {
            throw new RuntimeException(e);
        }
        return ReprintCalculator.calculateNumberOfRequiredInstructions(code);
    }
}
