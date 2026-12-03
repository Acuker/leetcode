class Solution {
    // 数字到字母的映射表
    private static final Map<Character, String> PHONE_MAP = Map.of(
        '2', "abc", '3', "def", '4', "ghi", '5', "jkl",
        '6', "mno", '7', "pqrs", '8', "tuv", '9', "wxyz"
    );
    
    public List<String> letterCombinations(String digits) {
        // 处理空字符串的情况
        if (digits == null || digits.isEmpty()) {
            return new ArrayList<>();
        }
        
        // 使用Stream的reduce操作实现笛卡尔积
        return digits.chars()
                .mapToObj(c -> (char)c)  // 将字符流转换为Character对象流
                .map(PHONE_MAP::get)     // 将每个数字映射到对应的字母字符串
                .filter(Objects::nonNull) // 过滤掉null值
                .reduce(
                    // 初始值：包含一个空字符串的流
                    Stream.of(""),
                    // 累积函数：对每个前缀和当前字母进行组合
                    (acc, letters) -> acc.flatMap(prefix -> 
                        letters.chars().mapToObj(c -> prefix + (char)c)
                    ),
                    // 组合器（在顺序流中不会使用）
                    (a, b) -> a
                )
                .collect(Collectors.toList()); // 收集结果到List
    }
}