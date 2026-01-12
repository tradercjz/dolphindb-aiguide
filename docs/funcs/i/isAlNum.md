# isAlNum

## 语法

`isAlNum(X)`

## 参数

**X** 是字符/字符串/SYMBOL 类型的标量、向量，或表。

## 详情

判断 *X* 是否只包含字母或数字。如果 *X* 中的所有字符都是字母和数字，该函数返回 true，反之返回
false。对于空字符串（STRING类型的NULL值），该函数返回 false。

当 *X* 是表时，函数仅作用于其中 CHAR、STRING、SYMBOL 列，其他类型的列将被忽略。

## 例子

```
isAlNum("123456");
// output
true

isAlNum("1And1");
// output
true

isAlNum("10.05");
// output
false

isAlNum(string());
// output
false
```

