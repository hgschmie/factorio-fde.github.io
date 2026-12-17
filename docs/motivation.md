---
title: Why I built FDE
---

## Preface and AI disclaimer

1) I have been using [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) for a while and built a few mods with it. If you are starting to tinker with Factorio mod development and can tolerate VSCode, it is probably good enough. If you don't look for an alternative, stop reading here and don't go any further. There is no need to do so, you are already using a tool that works for you.

2) If you are opposed to AI software development, think that all AI software is slop that needs to burn in a fire, or if you just don't want to use AI written software, you should stop here as well.

---

Still with us? Good!

This project would not exist without AI and a lot of it is AI generated. Including most of this website except for a few paragraphs of text. Like this one.

Finally, this was too good an opportunity to actually use AI in anger for a larger project. Everyone talks about "AI Software Engineering", this was my opportunity to use it in a low stakes setting to validate outcomes.

95% of the work on FDE was done by GPT Astra (6, 6.2 and 6.3) running on xhigh effort. If you are only used to the free or "pro" models, this is a different experience. Being able to give a vague "I'd like to have this and behave that way" prompt to a model and have it build something meaningful within a few iterations that may take multiple hours is amazing. Every software engineer should experience that before passing judgment on AI development.

## Why another Factorio development toolkit?

I don't like VSCode. Yes, that is the reason.

I have been domesticated for almost twenty years with Jetbrains IDEs and my fingers know the shortcuts. I have no urge to learn VSCode (even though it is the poster child of the "early '20ies, pre-AI" developer community. If such a thing exists).

Enter AI in 2026. The most important shift in AI, to me, is not "we will all be obsolete tomorrow" or "AI will kill us all". Not even "everything from here on will be slop" but the opportunity to go back to a world that has ceased to exist almost forty years ago:

The world of **Software for an audience of one**.

When I started tinkering with software, there was no Internet. Heck, there were no BBSes. You may have shared software on floppy disk or cassette tape with your direct community locally *IF* they were hacking with the same computer that you did.

If you had [something more exotic](https://de.wikipedia.org/wiki/Moppel), you were in a community of one. And you wrote all the software that you were using yourself. Which was easy, because the most complex software may hit 8KB (that is not a typo). And was written in Assembler.

AI brings this experience back. Obviously at a very different level. Modern software is a million (literally) times more complex and is often composed of existing libraries and tools.

_But I can build software for an audience of one again - Myself._

## FDE is "Software for an Audience of One"

I am sharing it [on github](https://github.com/hgschmie/intellij-factorio), because there may be someone out there that finds FDE useful and want to give it a try. Go ahead, it is MIT licensed for exactly that reason.

But FDE was built just for me. Every time there was an itch, I had AI scratch it. I have read some of the patches but none of the core code for the IDE plugins. If I did not like something (layout, position in the IDE), I told AI "change this" and it did.

On September 21th, I prompted codex:

`I have a visual studio plugin that works in combination with the lua language server to provide a development environment for the factorio game. How difficult would it be to port this functionality to Jetbrains intellij to get a similar developer experience?`.

I supplied it with the FMTK repository as a template and let it go to town. Within an hour I had something that could load a Factorio mod into IntelliJ and not crash right away.

On and off over the next three months, I kept iterating on FDE. It spawned [other open source projects](https://github.com/hgschmie/openrouter-review) which are also "Software for an audience of one".

FDE has become my daily driver for Factorio mod development about a month after I started the project, and it has been ever since. I can customize it exactly to my needs.

There were some really rough moments. Refining the process, I started to run into obstacles:

* The [EmmyLua analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust) has a lot of sharp edges (and went through a major refactor while I was integrating it).
* [lsp4ij](https://github.com/redhat-developer/lsp4ij) (which AI chose for the Language Server interface) missed out some features that I really wanted to have.
* The [IntelliJ-EmmyLua2](https://github.com/EmmyLua/Intellij-EmmyLua2) plugin was missing some features.
* FMTK has some problems with my use cases. And so on.

Each of those would have been a deal breaker 12 months ago. None of them matter anymore. AI happily forked all of the dependencies, patched them and built local versions that solve my problems. Some of the upstream projects eagerly accepted proposed patches, some took a few and then asked to hold off while they stabilize their code. Some rejected the patches. Every outcome is fine. The nature of open source means that I can build my own versions. I am grateful for the projects that took patches (even through they were obviously AI generated) and I understand the ones that don't.

This is a project that consists of Rust (for the analyzer), JavaScript (FMTK) and Java/Kotlin (Intellij-EmmyLua2, FDE itself). It uses a large API footprint from IntelliJ. Do an estimate how long it will take you without AI to build the necessary skills and knowledge and then the work itself. "Impossible for a hobbyist in their spare time" was my assessment before AI.
