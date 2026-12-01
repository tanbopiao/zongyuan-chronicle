# 宗源编年史 · 时序记事册 · zongyuan-chronicle

> 铭文：编年有序，事件不湮

## 逻辑本体

事件带时序入册，追加不改；按期取事；编年摘要按序归并。

## 架构

```
编年册（append-only 事件流）
  ├─ 记事 chronicle：事件按序入册
  ├─ 取事 timeline：按起止期取事
  └─ 摘要 annal：按序归并成编年摘要
```

## 算子注册

- `chronicle`
- `timeline`
- `annal`
