class Solution {
    public String reverseVowels(String s) {
        // Convert string to char array for easy swapping
        char[] chars = s.toCharArray();
        int left = 0, right = chars.length - 1;

        // Helper function to check vowels
        while (left < right) {
            if (!isVowel(chars[left])) {
                left++;
            } else if (!isVowel(chars[right])) {
                right--;
            } else {
                // Swap vowels
                char temp = chars[left];
                chars[left] = chars[right];
                chars[right] = temp;
                left++;
                right--;
            }
        }
        return new String(chars);
    }

    private boolean isVowel(char c) {
        return "aeiouAEIOU".indexOf(c) != -1;
    }
}
