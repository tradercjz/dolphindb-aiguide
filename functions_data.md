# DolphinDB Data Operations Functions

> **Complete reference for data manipulation functions**. [Back to Functions Index](./functions.md)

## Overview

This category contains 300+ functions for data manipulation including:
- Type conversion and data forms
- Sorting, ranking, and searching
- Null handling and filling
- Data generation and transformation
- Merging, joining, and reshaping
- Grouping and aggregation

---

## 数据类型与转换

- [array](./docs/funcs/a/array.md)
- [arrayVector](./docs/funcs/a/arrayVector.md)

## 生成


## 追加

- [append!](./docs/funcs/a/append%21.md)
- [push!](./docs/funcs/p/push_.md)
- [appendTuple!](./docs/funcs/a/appendTupel_.md)
- [memberModify!](./docs/funcs/m/membermodify.md)

## 删除、清理

- [clear!](./docs/funcs/c/clear_.md)
- [drop](./docs/funcs/d/drop.md)
- [dropna](./docs/funcs/d/dropna.md)
- [erase!](./docs/funcs/e/erase_.md)
- [pop!](./docs/funcs/p/pop_.md)
- [removeHead!](./docs/funcs/r/removeHead_.md)
- [removeTail!](./docs/funcs/r/removeTail_.md)

## 查找

- [at](./docs/funcs/a/at.md)
- [binsrch](./docs/funcs/b/binsrch.md)
- [cell](./docs/funcs/c/cell.md)
- [cells](./docs/funcs/c/cells.md)
- [col](./docs/funcs/c/col.md)

## 排序

- [denseRank](./docs/funcs/d/denseRank.md)
- [isort](./docs/funcs/i/isort.md)
- [isort!](./docs/funcs/i/isort_.md)
- [isortTop](./docs/funcs/i/isortTop.md)
- [isSorted](./docs/funcs/i/isSorted.md)
- [rank](./docs/funcs/r/rank.md)
- [sort](./docs/funcs/s/sort.md)
- [sort!](./docs/funcs/s/sort_.md)
- [sortBy!](./docs/funcs/s/sortBy_.md)

## 空值查找、填充

- [bfill!](./docs/funcs/b/bfill_.md)
- [ffill](./docs/funcs/f/ffill.md)
- [ffill!](./docs/funcs/f/ffill_.md)
- [fill!](./docs/funcs/f/fill_.md)
- [hasNull](./docs/funcs/h/hasNull.md)
- [ifNull](./docs/funcs/i/ifNull.md)
- [ifValid](./docs/funcs/i/ifValid.md)
- [interpolate](./docs/funcs/i/interpolate.md)
- [isNanInf](./docs/funcs/i/isNanInf.md)
- [isNothing](./docs/funcs/i/isNothing.md)
- [isNull](./docs/funcs/i/isNull.md)
- [isValid](./docs/funcs/i/isValid.md)
- [isVoid](./docs/funcs/i/isVoid.md)
- [lfill](./docs/funcs/l/lfill.md)
- [lfill!](./docs/funcs/l/lfill_.md)
- [nanInfFill](./docs/funcs/n/nanInfFill.md)
- [nullFill](./docs/funcs/n/nullFill.md)
- [nullFill!](./docs/funcs/n/nullFill_.md)

## 替换

- [replace](./docs/funcs/r/replace.md)
- [replace!](./docs/funcs/r/replace_.md)

## 移动

- [lshift](./docs/funcs/l/lshift.md)
- [move](./docs/funcs/m/move.md)
- [next](./docs/funcs/n/next.md)
- [nextState](./docs/funcs/n/nextState.md)
- [prev](./docs/funcs/p/prev.md)
- [prevState](./docs/funcs/p/prevState.md)
- [rshift](./docs/funcs/r/rshift.md)

## 合并

- [concatMatrix](./docs/funcs/c/concatMatrix.md)
- [join](./docs/funcs/j/join.md)
- [join!](./docs/funcs/j/join%21.md)
- [merge](./docs/funcs/m/merge.md)
- [union](./docs/funcs/u/union.md)
- [unionAll](./docs/funcs/u/unionAll.md)

## 分割

- [cut](./docs/funcs/c/cut.md)

## 过滤

- [conditionalFilter](./docs/funcs/c/conditionalFilter.md)

## 对齐

- [align](./docs/funcs/a/align.md)

## 展开、重组

- [flatten](./docs/funcs/f/flatten.md)
- [regroup](./docs/funcs/r/regroup.md)
- [reshape](./docs/funcs/r/reshape.md)
- [shuffle](./docs/funcs/s/shuffle.md)
- [shuffle!](./docs/funcs/s/shuffle_.md)
- [ungroup](./docs/funcs/u/ungroup.md)

## 分组

- [bar](./docs/funcs/b/bar.md)
- [bucket](./docs/funcs/b/bucket.md)
- [cutPoints](./docs/funcs/c/cutPoints.md)
- [dailyAlignedBar](./docs/funcs/d/dailyAlignedBar.md)
- [digitize](./docs/funcs/d/digitize.md)
- [groups](./docs/funcs/g/groups.md)

## 加载

- [loadNpy](./docs/funcs/l/loadNpy.md)
- [loadNpz](./docs/funcs/l/loadNpz.md)
- [loadRecord](./docs/funcs/l/loadRecord.md)
- [loadTable](./docs/funcs/l/loadTable.md)

## 编码转换

- [base64Decode](./docs/funcs/b/base64Decode.md)
- [base64Encode](./docs/funcs/b/base64Encode.md)
- [compress](./docs/funcs/c/compress.md)
- [decodeShortGenomeSeq](./docs/funcs/d/decodeShortGenomeSeq.md)

## 累积窗口

- [cumavg](./docs/funcs/c/cumavg.md)
- [cumbeta](./docs/funcs/c/cumbeta.md)
- [cumcorr](./docs/funcs/c/cumcorr.md)
- [cumcount](./docs/funcs/c/cumcount.md)
- [cumcovar](./docs/funcs/c/cumcovar.md)
- [cumfirstNot](./docs/funcs/c/cumfirstNot.md)
- [cumlastNot](./docs/funcs/c/cumlastNot.md)
- [cummax](./docs/funcs/c/cummax.md)
- [cummed](./docs/funcs/c/cummed.md)
- [cummin](./docs/funcs/c/cummin.md)
- [cumnunique](./docs/funcs/c/cumnunique.md)
- [cumpercentile](./docs/funcs/c/cumpercentile.md)
- [cumPositiveStreak](./docs/funcs/c/cumPositiveStreak.md)
- [cumprod](./docs/funcs/c/cumprod.md)

## m 系列

- [mavg](./docs/funcs/m/mavg.md)
- [mbeta](./docs/funcs/m/mbeta.md)
- [mcorr](./docs/funcs/m/mcorr.md)
- [mcount](./docs/funcs/m/mcount.md)
- [mcovar](./docs/funcs/m/mcovar.md)
- [mfirst](./docs/funcs/m/mfirst.md)
- [mfirstNot](./docs/funcs/m/mifirstNot.md)
- [mifirstNot](./docs/funcs/m/mifirstNot.md)
- [milastNot](./docs/funcs/m/milastNot.md)
- [mimax](./docs/funcs/m/mimax.md)
- [mimin](./docs/funcs/m/mimin.md)
- [mkurtosis](./docs/funcs/m/mkurtosis.md)
- [mlast](./docs/funcs/m/mlast.md)
- [mlastNot](./docs/funcs/m/mlastnot.md)
- [mLowRange](./docs/funcs/m/mlowrange.md)
- [mmad](./docs/funcs/m/mmad.md)
- [mmax](./docs/funcs/m/mmax.md)
- [mmaxPositiveStreak](./docs/funcs/m/mmaxPositiveStreak.md)
- [mmed](./docs/funcs/m/mmed.md)
- [mmin](./docs/funcs/m/mmin.md)
- [mmse](./docs/funcs/m/mmse.md)

## tm 系列

- [tmavg](./docs/funcs/t/tmavg.md)
- [tmbeta](./docs/funcs/t/tmbeta.md)
- [tmcorr](./docs/funcs/t/tmcorr.md)
- [tmcount](./docs/funcs/t/tmcount.md)
- [tmcovar](./docs/funcs/t/tmcovar.md)
- [tmfirst](./docs/funcs/t/tmfirst.md)
- [tmkurtosis](./docs/funcs/t/tmkurtosis.md)
- [tmlast](./docs/funcs/t/tmlast.md)
- [tmLowRange](./docs/funcs/t/tmlowrange.md)

## mTopN

- [mavgTopN](./docs/funcs/m/mavgTopN.md)
- [mbetaTopN](./docs/funcs/m/mbetaTopN.md)
- [mcorrTopN](./docs/funcs/m/mcorrTopN.md)
- [mcovarTopN](./docs/funcs/m/mcovarTopN.md)

## row 系列

- [rowAlign](./docs/funcs/r/rowAlign.md)
- [rowAnd](./docs/funcs/r/rowAnd.md)

## TA-lib 系列

- [dema](./docs/funcs/d/dema.md)
- [ema](./docs/funcs/e/ema.md)
- [gema](./docs/funcs/g/gema.md)

## 字符串

- [charAt](./docs/funcs/c/charAt.md)
- [concat](./docs/funcs/c/concat.md)
- [convertEncode](./docs/funcs/c/convertEncode.md)
- [crc32](./docs/funcs/c/crc32.md)
- [endsWith](./docs/funcs/e/endsWith.md)
- [fromUTF8](./docs/funcs/f/fromUTF8.md)
- [gmd5](./docs/funcs/g/gmd5.md)
- [ilike](./docs/funcs/i/ilike.md)
- [initcap](./docs/funcs/i/initcap.md)
- [isAlNum](./docs/funcs/i/isAlNum.md)
- [isAlpha](./docs/funcs/i/isAlpha.md)
- [isDigit](./docs/funcs/i/isDigit.md)
- [isLower](./docs/funcs/i/isLower.md)
- [isNumeric](./docs/funcs/i/isNumeric.md)
- [isSpace](./docs/funcs/i/isSpace.md)
- [isTitle](./docs/funcs/i/isTitle.md)
- [isUpper](./docs/funcs/i/isUpper.md)
- [left](./docs/funcs/l/left.md)
- [like](./docs/funcs/l/like.md)
- [lower](./docs/funcs/l/lower.md)

## 时间处理

- [addMarketHoliday](./docs/funcs/a/addMarketHoliday.md)

