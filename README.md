# geochem-project-template

[![CI](https://github.com/beici-dev/geochem-project-template/actions/workflows/ci.yml/badge.svg)](https://github.com/beici-dev/geochem-project-template/actions/workflows/ci.yml)

> 一键生成一个地球化学项目：目录、数据字典、工作日志、决定记录、Makefile、CI，以及两条规则。

## 为什么

每个新项目都该自带同样的骨架，而不是每次手搭：

1. **每个数字都能追溯到 `results/`。**
2. **每张图都能由 `make figures` 重画。**

## 用法

```bash
python3 create_project.py my-project
# 或指定目录
python3 create_project.py my-project ~/work/my-project
```

生成后的项目：

```
my-project/
├── README.md              问题、数据来源、复现命令、已知局限
├── CITATION.cff
├── LICENSE                代码 MIT，数据/文字 CC-BY-4.0
├── environment.yml
├── Makefile               test / figures / clean
├── data/
│   ├── raw/               原始数据（只读，不进 Git）
│   ├── processed/
│   └── DATA-DICTIONARY.md
├── code/make_figures.py
├── notebooks/
├── results/
│   ├── tables/
│   └── figures/
├── docs/
│   ├── log.md
│   └── decisions.md
├── tests/test_smoke.py
└── .github/workflows/test.yml
```

进去之后：

```bash
conda env create -f environment.yml
conda activate my-project
make test
make figures
```

## 测试

```bash
python3 -m unittest discover -s tests -v
```

## 非目标

- 不是 cookiecutter：零依赖的 Python 脚本，读得懂、改得动。
- 不替你选分析流程：`code/` 里只有一个可运行的绘图示例。

## 许可

代码 MIT。数据与文字 CC-BY-4.0。
