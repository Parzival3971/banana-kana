# Banana Kana 简体中文使用说明

Banana Kana 是适用于 BananaOS 双屏掌机 RG DS Plus 和 RG DS 的日语假名学习工具。可以学习平假名和片假名、查看笔顺、用触控笔描写，并通过单词和错题复习巩固记忆。

## 安装与更新

使用包含简体中文资源的构建包，解压到存储卡的 `roms/ports` 目录。确认启动脚本 `Banana Kana.sh` 和应用目录 `BananaKana/` 位于同一层，且应用目录中有 `data/zh-cn/`。插卡后，在 Ports 中打开 Banana Kana。

更新时覆盖旧版应用即可。学习进度保存在 `home/.config/banana-kana/`，切换语言沿用同一份进度。

## 选择语言

将 BananaOS 的菜单语言设为简体中文，重新启动应用即可。日语假名、读音和书写示范会保留，界面、记忆提示和单词释义会切换为中文。其他系统语言默认使用英文。

如需单独指定语言，可在启动脚本的第一行下方添加 `export KT_LANG=zh-cn`。改为 `export KT_LANG=en` 可固定使用英文，删除这一行即可恢复跟随系统。

[项目介绍、操作说明与构建方法（英文）](README.md)
