---
title: Motivation
---

## Preface and AI disclaimer

I have been using [FMTK](https://github.com/justarandomgeek/vscode-factoriomod-debug) for a while and for anyone starting to tinker with mod development and able to tolerate VSCode, it is probably good enough. If you are ok with FMTK and not look for an alternative, stop reading here and do not go any further. There is no need to do so, you are already using a tool that works for you.

If you are opposed to AI software development, think that all AI software is slop that needs to be burned in a fire or just don't want to use AI written software, stop here as well.

This project would not exist without AI and everything from here on out is AI generated. Including most of this web site with the exception of a few paragraphs of text. Like this one.

Because I have zero design skills and AI has some (which a designer might still call mediocre, slop and bad but it is still better than what I can do).

Finally, this was too good an opportunity to actually use AI in anger for a larger project. Everyone talks about "AI Software Engineering", this was my opportunity to use it in a low stakes setting to validate outcomes.

## Why another Factorio development toolkit?

I don't like VSCode. Yes, that is the reason. I have been domesticated for almost twenty years with Jetbrains IDEs and my fingers know the shortcuts. I don't have any urge to learn VSCode (even though it is the poster child of the "early '20ies, pre-AI" developer community. If such a thing exists).

Enter AI in 2026. The most important shift in AI, to me, is not "we will all be obsolete tomorrow" or "AI will kill us all". Not even "everything from here on will be slop" but the opportunity to go back to a world that has ceased to exist almost forty years ago: The world of **Software for an audience of one**.

When I started tinkering with software, there was no Internet (heck, there were no BBSes. You may have shared software on floppy disk or cassette tape with your direct community locally *IF* they were hacking with the same computer that you did.
If you had [something more exotic](https://de.wikipedia.org/wiki/Moppel), you were in a community of exactly one. And you wrote all the software you use yourself. Which was easy, because the most complex software may hit 8KB (that is not a typo). And was written in Assembler.

AI brings this back. Obviously at a very different level. Modern software is a million (literally) times more complex and is often composed from existing libraries and tools.

_But I can build software for an audience of one - Myself._

## FDE is software for an audience of one

I am sharing it on github, because there may be someone out there that finds FDE useful and want to give it a try. Go ahead, it is MIT licensed for exactly that reason.

But FDE was built just for me. Every time there was is an itch, I have AI scratch it. I have read some of the patches but none of the core code for the IDE plugins. If I did not like something (layout, position in the IDE), I told AI "change this" and it did.

On September 21th, I prompted codex: `I have a visual studio plugin that works in combination with the lua language server to provide a development environment for the factorio game. How difficult would it be to port this functionality to Jetbrains intellij to get a similar developer experience?`.

I supplied it with the FMTK repository as a template and let it go to town. Within an hour I had something that could load a factorio mod into IntelliJ and not crash right away.

Over the next three months, I kept iterating on FDE. It spawned [other open source projects](https://github.com/hgschmie/openrouter-review) which are also "Software for an audience of one".

FDE has become my daily driver for Factorio mod development about a month after I started the project and it has been ever since. I can customize it exactly to my needs.

There were some really rough moments. Refining the process, I started to run against obstacles:

* The [EmmyLua analyzer](https://github.com/EmmyLuaLs/emmylua-analyzer-rust) has a lot of sharp edges (and went through a major refactor while I was integrating it).
* [lsp4ij](https://github.com/redhat-developer/lsp4ij) (which AI chose for the Language Server interface) missed out some features that I really wanted to have.
* The [IntelliJ-EmmyLua2](https://github.com/EmmyLua/Intellij-EmmyLua2) plugin was missing some features.
* FMTK has some problems with my use cases. And so on.

Each of those would have be a dealbreaker 12 months ago. None of those matter anymore. AI happily forked all of those, patched them, built local versions that solve my problems. Some projects eagerly accepted proposed upstream patches, some took a few, then asked to hold off while they stabilize their codebase. Some rejected the patches. That is all fine. The nature of open source means that I can just build my own versions. I am grateful for the projects that took patches (even through they were obviously AI generated) and I understand the ones that don't.

Now I have a project that uses Rust (for the analyzer), JavaScript (FMTK), Java/Kotlin (Intellij-EmmyLua2, FDE itself). Uses a large API footprint from IntelliJ. Do an estimate how long it will take you without AI to build the necessary skills and knowledge and then the work itself. "Impossible for a hobbyist in their spare time" is the outcome.
