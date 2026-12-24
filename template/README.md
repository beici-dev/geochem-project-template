# {{PROJECT_NAME}}

## 问题

（这个项目要回答什么？一句话写清楚。）

## 数据来源

（数据从哪来、什么版本、放在哪里、是否公开。）

## 复现

```bash
conda env create -f environment.yml
conda activate {{PROJECT_NAME}}
make test
make figures
```

## 目录

```
data/raw/          原始数据（只读，不进 Git）
data/processed/    处理后的数据
code/              分析代码
notebooks/         探索性分析记录
results/tables/    结果表
results/figures/   图件（由 make figures 重画）
docs/log.md        工作日志
docs/decisions.md  决定记录
```

## 两条规则

1. 每个数字都能追溯到 `results/`。
2. 每张图都能由 `make figures` 重画。

## 已知局限

（写清楚不做什么、哪里不可靠。）
