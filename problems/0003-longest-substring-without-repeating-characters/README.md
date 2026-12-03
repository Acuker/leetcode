# 0003. 无重复字符的最长子串

> Longest Substring Without Repeating Characters · [力扣原题](https://leetcode.cn/problems/longest-substring-without-repeating-characters/description/)

| 难度 | 标签 | 语言 | 运行时 | 内存 | 通过时间 |
|---|---|---|---|---|---|
| MEDIUM | 哈希表/字符串/滑动窗口 | java | 41 ms | 47.1 MB | 2026-12-02 14:20 |

## 题目描述

给定一个字符串 `s` ，请你找出其中不含有重复字符的 **最长 子串**** **的长度。

 

**示例 1:**

```
输入: s = "abcabcbb"
输出: 3 
解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。注意 "bca" 和 "cab" 也是正确答案。
```

**示例 2:**

```
输入: s = "bbbbb"
输出: 1
解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。
```

**示例 3:**

```
输入: s = "pwwkew"
输出: 3
解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
     请注意，你的答案必须是 子串 的长度，"pwke" 是一个子序列，不是子串。
```

 

**提示：**

	- `0 <= s.length <= 10^5^`
	- `s` 由英文字母、数字、符号和空格组成

## 我的解法

代码见 [`solution.java`](./solution.java)，笔记见 [`notes.md`](./notes.md)。
