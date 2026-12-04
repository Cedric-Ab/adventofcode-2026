import java.util.Arrays;
import java.util.List;

public class ReprintCalculator {
    public static final List<Character> VALID_CHARACTERS = List.of('r', 'o', 'y', 'g', 'b', 'v');
    public static final List<Character> VALID_WILDCARDS = List.of('?');

    private static boolean isValidCode(String code, boolean allowWildcards) {
        for (int i = 0; i < code.length(); i++) {
            char c = code.charAt(i);
            if (!VALID_CHARACTERS.contains(c) && (!allowWildcards || !VALID_WILDCARDS.contains(c))) {
                return false;
            }
        }
        return true;
    }

    private static String trimWildcards(String code) {
        boolean foundNonWildcard = false;
        int trimFromStart = 0;
        int indexTrimFromEnd = 0;
        for (int i = 0; i < code.length(); i++) {
            char c = code.charAt(i);
            if (VALID_WILDCARDS.contains(c)) {
                if (!foundNonWildcard) {
                    trimFromStart = i + 1;
                }
            } else {
                foundNonWildcard = true;
                indexTrimFromEnd = i;
            }
        }

        if (trimFromStart == code.length()) return "";
        return code.substring(trimFromStart, indexTrimFromEnd + 1);
    }

    private static boolean isValidInstructionLength(String code, int instructionLength) {
        if (code.isEmpty()) return true;
        if (code.length() == instructionLength) return true;

        char[] pattern = new char[instructionLength];
        Arrays.fill(pattern, '?');

        String remainingCode = code;
        while (!remainingCode.isEmpty()) {
            int endIndex = Math.min(remainingCode.length(), instructionLength);
            String currentPart = remainingCode.substring(0, endIndex);
            remainingCode = remainingCode.substring(endIndex);

            for (int i = 0; i < currentPart.length(); i++) {
                if (currentPart.charAt(i) == '?') continue;
                if (currentPart.charAt(i) == pattern[i]) continue;
                if (pattern[i] == '?') {
                    pattern[i] = currentPart.charAt(i);
                } else {
//                    System.out.printf("Invalid instruction length: %s, pattern: %s, currentPart: %s%n", instructionLength, new String(pattern), currentPart);
                    return false;
                }
            }
        }
        return true;
    }

    private static int calculate(String code) {
//        System.out.printf("Calculating code %s%n", code);
        if (code.isEmpty()) return 1;

        for (int i = 1; i <= code.length(); i++) {
            if (isValidInstructionLength(code, i)) {
//                System.out.printf("Valid instruction length: %s%n", i);
                return i;
            }
        }
        throw new IllegalStateException("No valid instruction length found for code: " + code);
    }

    public static int calculateNumberOfRequiredInstructions(String foundCode) {
        if (!isValidCode(foundCode, true)) {
            throw new IllegalArgumentException("Invalid code: " + foundCode);
        }

        return calculate(trimWildcards(foundCode));
    }
}
