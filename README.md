# MAS Ignore TL Conflicts Submod

自动忽略 MAS / Ren'Py 字符串翻译重复注册冲突，避免第三方子模组或翻译包重复定义同一条 `old` 字符串时导致游戏启动报错。

## 功能

- 拦截 `renpy.translation.StringTranslator.add()` 的重复字符串注册异常。
- 当同一个 `old` 字符串被重复注册时，保留先加载的翻译，忽略后加载的重复项。
- 优先写入 MAS 的 `submod_log`，不可用时回退到 `renpy.log`。
- 兼容 Ren'Py 6.99 和 Ren'Py 8.2。

## 适用场景

这个子模组用于处理类似下面的错误：

```text
Exception: A translation for "Continue" already exists at ...
```

它只处理 `translate <language> strings:` 中的字符串翻译重复注册，不处理标签重复、变量重复、脚本语法错误或其它类型的子模组冲突。

## 安装

1. 下载最新版本源码压缩包。
2. 解压后，将压缩包里的 `game` 文件夹复制到 MAS 根目录。
3. 如果系统询问是否合并文件夹，选择合并。
4. 启动 MAS。

安装后的文件路径应类似：

```text
Monika After Story/
└── game/
    └── Submods/
        └── IgnoreTranslationConflicts/
            └── zz_ignore_translation_conflicts.rpy
```

## 子模组信息

- 作者：P
- 版本：1.0.0
- MAS 子模组简介：自动忽略 Ren'Py 字符串翻译重复注册冲突，避免冲突翻译文件导致启动报错。

## 行为说明

当多个翻译文件定义同一个 `old` 字符串时，本子模组采用“先加载者优先”的策略。后续重复项会被跳过，并在日志中记录类似信息：

```text
[IgnoreTranslationConflicts] Ignored duplicate string translation 'Continue'; kept game/Submods/...:1954, skipped game/tl/chinese/common.rpy:1328.
```

这能让游戏继续启动，但不会自动判断哪一条翻译更准确。如果你需要指定翻译优先级，仍应清理冲突翻译文件本身。

## 兼容性

- Ren'Py 6.99.12.4：已用最小冲突工程验证。
- Ren'Py 8.2.3：已用最小冲突工程验证。
- MAS 0.12 系列：按 MAS 子模组结构打包。

## 卸载

删除以下目录即可：

```text
game/Submods/IgnoreTranslationConflicts/
```
