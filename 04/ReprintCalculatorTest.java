public class ReprintCalculatorTest {
    public static void main(String[] args) {
        test("rgbrgbrgbr", 3);
        test("?rv", 2);
        test("o??v???y", 5);
        test("??bg?v??", 4);
        test("??b?????", 1);
        test("???", 1);
        test("rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r", 16);
    }

    public static void test(String codeInput, int numberOfRequiredInstructions) {
        int result = ReprintCalculator.calculateNumberOfRequiredInstructions(codeInput);
        if (result != numberOfRequiredInstructions) {
            System.out.printf("expected %d actual %d for %s%n", numberOfRequiredInstructions, result, codeInput);
        }
    }
}
