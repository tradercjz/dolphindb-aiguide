# loadVocab

## 语法

`loadVocab(filePath, vocabName)`

## 参数

**filePath** 字符串标量，词库文件的路径，可以是相对路径或绝对路径。

**vocabName** 字符串标量，用于指定加载后词库的名称。

## 详情

将指定路径下的词库加载到内存中，用于文本向量化处理。

## 例子

```
loadVocab("/home/data/vocab.txt", "vocab1")
```

相关函数：[unloadVocab](../u/unloadVocab.md), [tokenizeBert](../t/tokenizeBert.md)

