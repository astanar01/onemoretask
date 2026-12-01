# What's new

## 2026-12-01

- Build cards now run fewer tests and wait less.

## 2026-11-29

- When Claude asks you to pick from sounds or pictures in a question with several parts, each one now shows under the part it belongs to, not all under the last part.
- After you send a fix check back to Claude, the chat no longer gets stuck on "1 step" once Claude is finished. You can move the card to done without reloading the page. Claude is also told to only read the check, not to fix things again.

## 2026-11-28

- When a check of a fix comes back, each finding now shows in its own box, like the review's findings, with a big green Fixed when it was fixed.
- When Claude says it fixed the findings, each fixed one now always gets the big green Fixed, however Claude wrote it. Ones it skipped do not.
- When the check of a fix finds nothing wrong, the button now says Send check to Claude. Claude then only reads it and finishes the task, instead of being told to fix things again.

## 2026-11-27

- Antigravity cards and Antigravity code reviews now run in Auto, like Claude cards, so they stop to ask you much less. Safe steps just happen; only risky ones still ask on the card. Cards that may only read keep asking first, so they still cannot change your project.

## 2026-11-26

- With simple words on, when you have to do something yourself, the card still tells you the exact key to press or line to type.
- When the helper is about to stop right after saying "still working", it now gets a nudge to keep going or say it is done, so a card no longer looks stuck halfway.
- On a card that only reads, the helper can now look at the list of branches again without being stopped by mistake.
- The big green FIXED now also shows when the helper writes "fixed" at the end of a note's title, which is how it usually says it.
- When you ask for a fix after a review, the fix now keeps your feature working the way it was meant to, and a second quick check makes sure of it by itself. Each problem a review finds also says if fixing it would change how things work.

## 2026-11-25

- If a folder is locked so nothing can be added to it, the board now says so when you add it, instead of saying "the board changed in another window" each time you make a card.
- When a helper's notes about a problem come back as fixed, that note's box now shows a big green FIXED.
- When Claude stops after telling you to merge, the "Merge worktree" button now shows on the card, even if the card is still in In Progress.
- The Roadmap button now shows how much of all your milestones is done, as a percent.
- In the Roadmap, the ✕ on a line asks "Delete?" first, and a second click removes it. Each line has dots on its left: grab them to drag the line up or down.
- When a helper checks Claude's work and you answer it along the way (a yes, or any reply), the card still offers to send what it found back to Claude.
- When Antigravity stops because it wants to run a command outside its safe box, the card now asks you, with Allow, Allow always and Deny buttons.

## 2026-11-24

- Sound clips on a card now play right there. Press play to hear them, and drag along to any part. This works for sounds Claude makes and for ones you drop on a card. A clip keeps playing when the card updates.

## 2026-11-23

- You can now send a card to Antigravity, Google's helper, the same way as Codex. It stays inside your project. When it needs your yes, the card says what it wants to do and gives you Allow, Allow always and Deny, like Claude.
- Codex and Antigravity now follow your same rules and use the same helpers and skills as Claude, the skill notebook included.
- When you check the work twice with two different helpers, the button to send what they found now goes to the helper who did the work, not to the first checker.
- Each helper now has its own color dot: orange for Claude, green for Codex, blue for Antigravity. Every message on a card says which helper wrote it, and the Summary shows who worked on the task and what each one did.

## 2026-11-20

- A new MCP button at the top lists every MCP Claude can use in your project and shows if each one works. A small number on the button counts the ones that do not.
- Claude's space-saving helper (context mode) works again in tasks you start from the board. Before, it stayed off in every task when the board was opened from a window left open for days.
- Typing on the board no longer stutters while Claude works. The board now only redraws the cards that changed, and waits while you type.

## 2026-11-19

- Claude no longer gives you an answer button like "I will type it" that sends nothing you typed. When it needs you to write something, it asks that as its own question.
- You can now watch Claude work. While it works, the card shows each step it takes and the last thing it said, as it happens, and the small card on the board shows its newest step. Click the "Working" line to see every step with its time. Codex cards show their steps too.

## 2026-11-18

- A card you first closed with only a picture now still gets a real name when you send it, instead of staying "Untitled". This works for Claude and Codex.

## 2026-11-17

- The list of OpenAI models you can pick now stays up to date by itself, so new ones like GPT-6.2 show up without you having to open Codex first. A board left open picks them up too.

## 2026-11-15

- When Claude asks about several things, each with its own paragraph, the choices for each one now sit right under its paragraph instead of all at the bottom. A last line like "Want any of these?" sits below all the choices.
- Each question Claude asks now has an "Add a note" link under its choices. Click it to write a few extra words for that question, and they go with your answer, even when you type your own answer in the reply box. When Claude asks several things at once, a note on its own now counts as the answer for that question, so you can send without also clicking a choice.
- Setup now brings the helper that keeps long outputs out of the way up to date. If something on your computer is too old for it, setup now says so plainly instead of leaving it half working.
- Making a repo for a project now shows the list of big folders you can leave out, and it only ever saves that project's own folder, never a folder above it.
- Two quick replies on one card no longer wake two copies of Claude: the second one waits and is passed on as a note. A short hiccup in Claude's session list no longer makes cards say "Session was removed".
- With the board open in two tabs, a card that moves by itself no longer shows "Please redo your last change". A half-typed subtask and a column name you are typing no longer get wiped while cards update.
- Deleting a worktree you then cancel leaves its running app alone, and an app that will not stop is now stopped for real. Removing a project from the board also turns off its weekly skill review.

## 2026-11-14

- You can now add any file to a task or a reply, not only pictures. Paste it, drop it or use the clip button; it shows as a small tile with its name, and Claude gets it with the task.
- When a project gets new tools and Claude stops to ask if it may use them, the card now asks you too. Pick "Use it", "Always use new ones" or "Don't use" right there, with no need to open Claude yourself.
- When a task's folder has no saved history yet, the task now shows a "Create repo" button. Click it to start one, even if you did not pick "Use a worktree".
- When you ask Claude for a new card, it now shows the card it wrote right in the chat with an "Add it" button. Press it and the card goes on your board.
- A card that runs on Claude can now pick Codex helpers too, and you can see them working in the helper list.

## 2026-11-12

- When Claude checks the work and finds things to fix, buttons show under what it found: "Fix everything", "Fix finding 1", "Fix finding 2" and so on. Pick the ones you want, then press Send to have them fixed.
- When Claude asks you several things at once, each picture now sits right under the question it is about, not all at the end.

## 2026-11-11

- Sending only a picture, with no words, no longer makes the box where you write to Claude vanish until you reload the page.

## 2026-11-09

- The model lists now show each model's number, like Opus 5.5 or Fable 5.2, so you know which one you pick.

## 2026-11-08

- The Decisions tree is much shorter now. The picked choices sit on one straight line, with the other choices close around them.

## 2026-11-05

- In the Decisions tree, the choices Claude did not pick now get a solid box when you point at them, so you can read them.

## 2026-11-04

- In the Observations window you can now have the full skill review run on its own, on the days and at the time you pick, even when the board is closed.
- Claude's helpers no longer fail to start when you open the board from its icon instead of a terminal. That failure also made cards say "Could not connect to MCP".

## 2026-11-03

- Setting up the board now gets the newest code search helper, and swaps an old one for it. The old one kept stopping in the middle of a task, which made cards say "Could not connect to MCP".
- Plan first now stops to ask if the idea is the right one before it plans, and a fresh helper tries hard to prove the plan wrong. Before it says it is ready, another fresh helper reads the plan as if it had to build it.

## 2026-11-02

- The small "Used 5 MCP tools" line now stays in a card's chat for good, even when the card is done or the board starts again. Click it to see when each tool was used.
- When you start a new card and tick "Close the old card", the old card now goes to Done. If it still has work to merge, it stays in Review so you don't lose sight of it.

## 2026-11-01

- Plan first now writes down exactly what the finished work must do. Build this plan then writes checks for each point first, shows they fail, and builds until they all pass, with a list that ticks off as it goes.
- The Plan button is now called Roadmap, so it no longer looks like the Plan first tick on a card. On the Roadmap, tick a task to mark it done without sending it to the board. Each task now has its own Send button, in place of Send ticked.
- New tick on a new card: "Plan first". Claude talks through your idea, asks you questions and writes a plan, and changes nothing in your project. While it works, you watch a tree of goals and choices grow beside the chat, with the list of files it found. When the plan is ready, "Build this plan" starts a new card that follows it, and the plan opens with all that card needs to know.
- The plan now lives only in Conversation, with no extra Plan tab: press a document's name to read it right there, and the finished plan opens by itself. It always fits on the screen, and it no longer shows up on a new card or on another card. "Build this plan" also moves the plan's card to done.
- A new card's chat now shows every time an outside helper tool was really used, with the time and what it looked for. Click the small "Used 5 MCP tools" line to see them. The line that listed all these helpers at the start is gone.

## 2026-10-31

- The board now clears out old memory notes about files that are gone, without asking you each time. Open "Memory clean-up" in the menu to see what went and why, and to bring any note back. Notes marked as key decisions wait for your say. Nothing can go on its own until the board has watched for 90 days.

## 2026-10-30

- A finished card with a recap now has a "Start new card from this" button. The new card starts with that recap, and you can add what it should do. If the card did more work and a newer recap can't be written, the new card still starts from the older one and tells you.

## 2026-10-28

- The Conversation tab now shows when Claude or Codex is hooking up to a helper tool or waiting on one, and says when a helper could not start.
- Closing or reloading the board while it checks for updates no longer fills the board's window with a long error message.

## 2026-10-27

- On a "just answer me" task, Claude's answer gets onto the card more often. Before, it could get stuck and ask you to post it yourself.
- On the Plan page, a task with smaller tasks under it shows how many of them are done, like 2/9. Each plan also shows how far along it is, like 40%.
- Pressing Plan while a task is open now shows the Plan page. Before, the open task covered it.
- The Merge button asks Claude to add the finished work to your project and clean up its copy again. If something gets in the way, Claude asks you.
- Run app now remembers how Claude started your app the first time, and starts it again by itself after that.
- The check that asks "is this card for another project?" now only runs when the card seems to talk about another project, so most cards are sent sooner.
- A new card's name and tags now show up faster: the board keeps Claude ready to go. If Claude is still quiet after 8 seconds, the board asks again and takes the first answer.

## 2026-10-26

- A task that works in its own copy of a project now shares Claude's main code map instead of making a big new one, so your disk stops filling up. When the task's work is added back to the project, the main map picks it up.

## 2026-10-25

- Claude now always looks through all of a project's code, not just part of it. When it learns that something changed, it replaces the old fact in its memory instead of keeping both.
- On the Plan page, a task can now have its own smaller steps. Click the + on a task to add them. When you send the task, its steps go to the board inside its card. A task only counts as done when all its steps are done too.
- A new Plan button at the top of the board. Make a goal, write the tasks it needs or let Claude suggest some, and send them to the board when you are ready. The goal shows up in To Do as one big card with the tasks inside, and the Plan page counts how many are done. Click Plan again to go back to your board.

## 2026-10-24

- A card set to "answer only" now always shows Claude's answer. Before, an answer with code words in it could get lost, and the card said Claude was stuck.

## 2026-10-23

- When Claude asks you a question on a card that has its own copy of your project, the "Run app" button now stays next to "Reply in Conversation", so you can try the app before you answer.
- When a card says which model its helpers should use, they now use that model, also when you open a finished card again. Before, they could quietly use a bigger one.
- A card set to "answer only" now never does the work, even if you say "go ahead". It tells you to start a new card for that, with the "Create new task" button.

## 2026-10-22

- The helper that writes down ideas to make Claude's skills better is now the newest version. It checks itself better when it starts and keeps its notes safer. The Update button now brings you its newest version too.
- New skills made from the helper's ideas now stay in the project they came from, so other projects don't fill up with skills they never use.

## 2026-10-21

- When you send a task, you can now pick how hard Claude should think, from Low to Max, next to the model. A new task made from an old one keeps the old one's choice.

## 2026-10-20

- New "Simple words" switch under the gear button. Turn it on and Claude writes its messages on the cards in easy words, with no hard grown-up terms. The Summary of a finished card uses easy words too.
- The board does less work when nothing is running, so your computer stays cooler. It also opens faster after a restart.

## 2026-10-19

- The tree of Claude's choices now also shows at the top of the Summary tab, so you can see what Claude picked without opening the Conversation tab.
- The tree of Claude's choices now has a line around it, so you can see where it starts and ends. Click the purple "Decisions" button above it, which shows how many choices there are, to fold the tree away or open it again with a smooth slide. It stays the way you left it.
- When a choice in the tree has too many words to fit in the tree's strip, the big copy you see when you point at it now spreads over the whole screen, so you can read every word.

## 2026-10-18

- Claude's choices on a task now show as one tree that goes from left to right at the top of the Conversation tab. Each new choice grows from the one picked before it, and the tree grows on its own as Claude decides.
- The tree of Claude's choices now stays at the top of the Conversation tab while you scroll down through the messages. It is smaller now, and a choice grows bigger when you point at it, getting wider when needed so all its words show inside the tree.

## 2026-10-17

- Claude can no longer move your main project folder to another version of the work. Before, a task you said "go ahead" on could do that, and then joining other tasks' work into it got stuck. If it is already on another version, Claude can still move it back to the main one.
- In the list, a card now has the "New task from this" button and the check that says if a new task is a good idea.

## 2026-10-15

- The top of the board now says "OneMoreTask" and its version number, which goes up each time a new version comes out. The Update button shows which version you will get.
- When a newer Claude Code is out, a button at the top tells you. Click it, say yes, and the board updates Claude Code for you.
- When Claude has questions for you, they now always show on the card with a button for each answer. Before, Claude sometimes asked in a hidden window, and the card only said it was waiting.
- When Claude asks if it may do something, the "Allow" button on the card works again. Before, it sometimes said "the prompt has no such choice".
- A task you send to Claude now goes to the top of the next column, not the bottom. And you can scroll a long column again while Claude works: it no longer stops your scrolling every few seconds.
- The Update button now works away from home too, like at a friend's or in a café. Before, some places stopped it and it said the update failed.
- "Create repo" now works on very big folders. Before, it gave up after a minute and then said it could not create the repo. It now waits and tells you it can take a few minutes. It also shows the biggest folders with their size, so you can tick the ones to leave out.
- When Claude asks you several things at once, you now click one answer for each, then press "Send answers". No more typing letters like "1a 2b".
- Notes that pop up now make a little sound, also in Chrome and Edge. You can turn the sound off under View, "Notification sound".
- Pressing Send twice by mistake no longer starts two helpers on the same task.
- A reply that starts with a list ("- fix this") now reaches Claude. Before, it failed.
- Claude can no longer post an empty update on a task, or one that is just a dash.
- If a task's saved messages get damaged, they are kept aside instead of being wiped out by the next message.
- Tasks keep updating even when Claude's chat history folder is missing.
- If sending a task fails halfway, Claude no longer keeps working on it out of sight.
- If another app already uses the board's address, the board tells you so instead of opening that app.
- If Claude saved work in a side place the task does not know about, the task now tells you, so that work is not lost.
- A new task now gets its name much more often. Before, a task written as a question ("why does this break?") often stayed "Untitled". It also works now on computers where Claude was set up in a less usual way. And when Claude can't find a name, the bottom of the board says why.
- The three dots on task cards are gone. Click the card to open it, like before.
- The bar at the top no longer gets squashed when the window is short. Its buttons stay whole.
- In the list view, you can now drag the edge of the list of tasks to make it wider or narrower. Double-click the edge to put it back.
- The little tag on each card now has its own color for what Claude is doing: working, checking the work, writing the recap, merging, waiting for you, finished or gone. Writing the recap and merging now say so in words too.
- A task that is waiting for you now says so: it gets an orange edge, and finished work shows a "Waiting for you" tag until you answer, merge it or mark it done. The count at the top counts these too.
- In the list, one Create new task button at the top now makes a new task. The small + next to each group is gone. The new task always lands in To Do, and you see it there even while you search.
- In the list, the Filter button is gone. To find tasks, type in the search box at the top.
- In the list view, the list of tasks is now half as wide, so the open task gets more room. Long names get cut short with "…" instead of spilling out.
- When Claude asks you to pick, the choices are now buttons: click one to answer, or type your own. When Claude picks for itself, a check mark shows its choice.
- Turn on Notifications in the View menu to get normal pop-ups from your browser when Claude needs you or is done. Click one to open that card. With the board open in many tabs, you still get just one pop-up, and the board stays quick. The odd "Script Editor" pop-ups are gone.
- The top bar now shows which version the main copy of the app is really on, instead of always saying "main".
- You can now see all your tasks in one list, grouped by step, with the task you pick open right beside it, laid out like before: its choices on the left and the chat on the right. A Filter button picks which ones to show. The board view is still there in the View menu.
- When you send a task that looks like it belongs to another of your projects, the board now asks first. You can move it to that project and start it there, or keep it where it is.
- When Claude picks between options, its card now shows the choice as a small tree: what was asked, each option, which one was picked and who picked it.
- A card that only answers now gets a Create new task button when you ask it for work. The work goes to a new card that starts from this one's summary, so this card stays as it was.
- Making a new task from a finished card now works, even right after you finish it. Before, it showed an error while Claude was still writing the summary, or after it was done.
- Claude can no longer post a card message in another language than the one you wrote in. If you write in English, a message in French gets stopped, and Claude has to write it again in English.
- Claude's messages are easier to read: titles are bigger, there is more room between parts, and lists breathe. Tables, code boxes and quotes now show as real tables, boxes and quotes. Each review finding sits in its own card: a coloured tag for how serious it is, the title, then Where, Problem, Fix and Proof lined up, with the fix in its own box.
- When you press Send to Claude, the task page now switches to its summary at once. Claude gets started in the background while you look.

## 2026-10-14

- A card that went quiet now has a New task from this button. It writes a short summary of the work and makes a new card from it, so the next one starts light.
- When you press Send to Claude, the card now moves and shows it is sending right away. Its name and tags fill in a moment later, so it no longer looks stuck.
- If you write to Claude just as it finishes a task, the card now shows it working again while it does what you asked, instead of saying it is ready to merge.
- A task you leave without a name now gets a short name that says what it is about, written by Claude from what you wrote, instead of "Untitled".
- A new task with no tags now gets a few tags picked by Claude from what you wrote. It reuses the tags you already have, so you don't end up with both "bug" and "bugs", or "fix" and "fixes".
- A card no longer shows the Review code button once a review was already started, or once its work was merged. It comes back after you send a new message, but not when you only try the app.

## 2026-10-13

- When you scroll down a long column, like Done, it now stays where you left it instead of jumping back to the top a few seconds later.
- The buttons at the top (observations, unpushed work, update) now change by themselves right when Claude's work moves on, and catch up as soon as you come back to the window. No need to reload the page anymore.
- The Review code button no longer asks you to pick a budget. Every review now uses the same medium one, like it almost always did.
- Code reviews now also check that the work did what the card asked and follows the project's rules. A bug that was already there before is named in one line, and a second review says what changed since the first.
- Ticking "Answer only" now picks a quick, cheap helper for you: Haiku, or Luna when only Codex is set up. You can still pick another one.
- When a project has saved work that is not sent up to GitHub yet, an orange "↑ N unpushed" button shows at the top. Click it to see the list, and use "Push to remote…" there to send it up to the place you pick.

## 2026-10-11

- The Update button now also brings the helpers Claude works with. If you had an older board without them, they get set up on their own when the board starts again, and the button says "Setting up tools…" while it works.
- Under Tags, the tags you use most now show up on their own. Click one to add it to the task.
- Moving a card to Done now always gets it a summary. Before, if you moved it at just the wrong moment, the summary was skipped without a word.
- The Update button now puts in the new version even when you changed things in your copy, and keeps your changes. If the two don't fit together, it stops, changes nothing and tells you why.
- Renaming the Review or In Progress column no longer stops cards from moving there on their own.
- The board can now talk French. Open the View menu, pick Français under Language, and everything on the page changes. Pick English to go back.
- When a card's job is about another language, like translating into French, Claude now still answers you in the language you wrote in.
- When you tick "Answer only", the "Use a worktree" box now shows as off, because Claude won't use a side copy for it. Untick "Answer only" and your old choice comes back.
- When you fix or review the notes Claude keeps about its own skills, Claude now always works right in your project, never in a side copy.

## 2026-10-10

- The merge button now names the branch it merges into, like "Merge worktree to dev". Before, it always said "to main", even when the task was made from another branch and merged there.

## 2026-10-09

- Installing the board now also sets up the three helpers Claude works with: one that maps your code, one that remembers things between tasks, and one that keeps big outputs out of the way. Starting the board wakes up the memory helper.
- A task you send no longer stays on "Ready to send" while Claude is already working on it, even if you switch to another project while it starts.
- Each helper in the Subagents list now shows how much it holds in mind right now, the same number Claude Code shows, instead of a much bigger running total.
- Words you type in a task's message box but don't send now stay with that task. Other tasks show their own box, not yours.

## 2026-10-07

- Each card now shows how full Claude's memory of the chat is, like "14% ctx", and turns orange then red when it gets close to full. Open the card and look under "Context" to see how much it holds now, the most it held, and the most its model can hold.
- When you open the project list, a turning arrow shows next to each project where Claude is working right now.
- You can now pick who checks the work right next to the "Review code" button. When Codex checks Claude's work (or Claude checks Codex's), a "Send findings to Claude" button gives the list of problems back to the one who did the work, so it can fix them.
- Cards stop telling you about the weekly skill check. The Observations button now shows a "review due" mark when that check is due.
- Each card now shows how many tokens Claude used on it, its helpers included, under "Tokens used". Each helper also shows its own count. The big number only counts new words, not the old chat Claude reads again at every step.
- You can now pick an OpenAI model for a card, and Codex does the work instead of Claude. You can also pick who checks the work. When Codex splits the work between helpers, the card shows each helper and counts their tokens too. You can pick an OpenAI model for Codex's helpers too, like you can for Claude's.
- When Claude finishes and then adds a small note right after, the card now shows it as finished. Before, it said "stopped" even though the work was done.
- The Allow, Allow always and Deny buttons now work for long commands too, and when Claude asks about two things in a row. Before, the card just came back and Claude kept asking. If an answer still cannot be given, the card now says why. When Claude asks the very same thing twice, the card no longer says your answer failed: it tells you the second one is waiting. When Claude only offers yes or no, "Allow always" now says yes once and tells you so, instead of failing.

## 2026-10-06

- When Claude stops because its safety check keeps failing, the card now says so and the board gets Claude going again by itself after a minute. Before, the card just said "stopped" and waited for you.

## 2026-10-05

- When Claude asks if it may do something, you can now answer right on the card: Allow, Allow always or Deny. No need to open a terminal anymore.
- Helpers that Claude sent off and that already came back now show as finished. Before, they all looked "running" again each time you sent Claude a new message, even though they were doing nothing.

## 2026-10-04

- When Claude stops to ask if it may do something, the card now says "Claude asks permission" and shows what it wants to do (even right after Claude said it was done), with a button to copy the command that lets you answer. An old question you already answered no longer shows as a new one.

## 2026-10-02

- Claude no longer slips a task into a hidden copy of your project on its own. If your computer was set up that way, your changes seemed to vanish, the Run app button was missing, and the app started without them. Now only the board makes a copy, and only when the card's box is ticked.
- The "Use worktrees" box left the gear menu. Each card now has its own "Use a worktree" box, ticked for new cards. Untick it and Claude works right in your project folder. The choice is saved on the card, so an older window can no longer send a task the wrong way. If your folder has no git repo, the box that pops up now has a button to send the task without a worktree.
- The project list now drops down under the project name instead of covering it, so you can still see where you are.

## 2026-10-01

- The Subagents list is now short: each helper takes one line. Click a helper to see what it did last and the skills it used, and click again to fold it back. A helper that is still working also shows what it is doing now.
- When a task is split between helpers and you answer Claude's question, Claude now hands the new work to helpers again instead of doing it all alone.
- When a task is split between helpers, Claude now picks the right helpers' guides for each part and tells them to read those first, so each helper works the way the project wants.
- Each helper in the Subagents list now shows the skills it used, so you can see what each one is following.
- The "Next action" box now always shows "Merge worktree to main" and "Review code" side by side. You no longer have to read the changes or wait for a check before you can merge. To read the changes, open the Changes tab.
- When you press "Run app" on a website task, Claude now opens it in a new tab for you. Web addresses Claude writes on a card can now be clicked too, and open in a new tab.
- In the Changes tab, clicking an open change again now closes it. Before, it just opened the same thing again.
- A card in Done whose changes are not in your project yet now has a "Merge worktree to main" button in its "Next action" box. Before, the button never showed there.
- The board now notices when another window changed it (a card moved, a note typed) and shows the change within a few seconds, so you no longer need to reload the page. If you change something in an old window, the board reloads itself and asks you to do that change again, instead of putting the old board back. Sending a card to Claude from an old window does not start Claude; the board asks you to send again. The last change you make before closing the page is kept.
- While Claude is working, a small arrow turns in a circle next to "Work in progress" and on the card's "Claude: working" label, so you can see it is still busy and not stuck. It sits in the middle of the words and grows with the text size.
- When you send a message to a task that is done, it is not done anymore: it moves back to In Progress while Claude works on it.
- An open card has a new look. The left side shows the task's name, its column and priority, and a "Next action" box that tells you what to do now: wait, look at the changes, bring them in, or mark the task done. The big button there is the one to press. Under it, small fold-out rows hold the technical bits, the helpers Claude used and the words it was given.
- The right side of an open card now has four tabs: Summary (what Claude did, what changed and whether it is in your project yet), Changes (the files and saved changes, click one to see the difference), Conversation (all messages, with the reply box at the bottom) and Images. Finished tasks open on Summary, busy ones on Conversation.
- The "Next action" box looks at your project for real: it counts files that are changed and saved changes that are not in your main copy yet, so "nothing to merge" is only said when it is true. If it cannot look, it says so instead of showing zero.
- The orange note that a reply will cost more because Claude's memory went cold now sits right above the reply box and says how much it will reload.
- The row of buttons at the bottom of a card is gone. Deleting the task or its separate copy is under the "⋯" menu at the top right; the "Review code", "Run app" and "Merge" buttons moved into the Next action box and the Changes tab.
- The top bar is tidier: theme, text size and "Show subtasks" are under "View"; "Use worktrees" and the Changelog are under the gear button.

- When the board starts again, each card fills in as soon as it is ready, open cards first, instead of all of them staying empty until the very end.
- A small box at the top of the board shows which copy of the board you are using. It turns orange when you are on a task's separate copy instead of your main one, and you can pick another copy there to jump to it. The board will not throw away the copy it is running from: go back to main first. The top bar now stays on one line.
- While "Delete worktree" is working, the whole board turns grey and shows "Deleting the worktree…", so you cannot click anything by mistake until it is finished.
- If you write to Claude on a card after its separate copy was thrown away or brought into your project, Claude now gets a fresh separate copy to work in, so your own copy stays as it is.
- The "Claude finished" and "Claude needs you" pop-ups now wait until the card has moved or shows the change, so you no longer look at the board before it is ready.

## 2026-09-30

- A card with its own separate copy of your project now has a "Delete worktree" button, in any column. It throws that copy away without bringing its changes in. If the copy holds work you would lose, a small window shows it and asks first.
- An open card now shows a "Skills used" box on the left: the special helpers Claude picked up while working on it, and how many times it used each one.
- Moving a card to Done no longer adds it to a list of changes in your project. Nothing on the board used that list.
- There is a new "Use worktrees" box at the top, under "Show subtasks on board". When it is ticked, Claude does each task in its own separate copy of your project, so your own copy stays as it is. When Claude is finished, the card has two new buttons: "Run app from worktree" to try the changes, and "Merge worktree to main" to bring them into your project. If something goes wrong when bringing them in, Claude tells you on the card. If your project does not keep its history yet, a small window asks if the board should set that up; your tasks and your secret ".env" settings are kept out of it. A card you move to Done before bringing its changes in now tells you so.
- In a new card, the model picker is only as wide as the model's name, and "Send to Claude" stays on one line.
- In an open card, the left side is now narrower (a quarter of the width), so Claude's messages on the right get more room.
- A card you move to Done now shows at the top of the Done column, not at the bottom, so the newest finished work is first.
- When you move a card to Done, its message box is greyed out until Claude's summary of the work shows on the card.

## 2026-09-29

- When you move a card to Done, Claude writes a short recap of what was decided, why, how and what came out, and shows it on the card. Then it closes that card's Claude work so it stops piling up and taking space. If you write on the card again later, a fresh Claude starts from that recap. A message you send while the recap is being made is kept and given to that fresh Claude.
- When another project needs you, an orange star shows inside the project list, even while you look at a different project. Open the list to see which one.
- The small check mark at the top of each column is gone. Only the Done column counts as done now, so Move to done always lands in Done.

## 2026-09-28

- The Observations window has a new Run full review button. It makes a card where Claude looks at all the notes and asks you which ones to use.
- There is a new Changelog button at the top. It shows what changed in the board.
- You can grab a card and move it up or down to change its order.
- There is a new Update button at the top. It turns green when a newer board is ready, and one click gets it. It stays hidden when you already have the newest one. On Windows, the board now always comes back after an update.
- The Review code button only shows up when Claude changed something on the card.
- There is a new "Answer only" box. Claude looks into your question and answers on the card, without changing anything.
- Notes you type on a card now reach Claude right away.
- The list of messages on a card no longer goes blank while Claude is writing.
- New cards remember your last choice of Claude and of helpers.
- When you move a card to Done, it is added to your project's list of changes.
- Messages on cards look nicer, with bold words, headings, and dot lists. Problems found in a review get small colored badges.
- Setting up the board now makes a shortcut you can double-click to start it.
- The board has its own little picture in the browser tab.
- The board is safer. Other websites can no longer talk to it.

## 2026-09-27

- You can send Claude a note on a card while it works. The note goes straight to Claude.
- The list of messages on a card no longer jumps to the bottom while you scroll up to read. It follows new messages again after you send one.
- Each card shows a row for every helper that is running.
- A card says "Code review" while Claude is checking the work.
- The Review code check costs less now. It tries out every problem it finds to prove it is real.
- The project menu marks projects that have work waiting for you, with a star and a number.
- There is a new Observations button. It shows tips Claude wrote down to get better at its work, and you can apply them.
- Claude now answers in your language.
- The board now works on Windows computers too.
- Cards no longer slide into other columns by mistake.
- The card window and the Observations window now start below the top bar. The card title sits on the left side.
- When something goes wrong, the card window shows the problem above its buttons.
- The Review code, depth, and Move to done buttons have more space between them.

## 2026-09-26

- There is a new Review code button in the Review column. Claude checks the work on that card for mistakes.

## 2026-09-24

- You can pick how the board looks: like your computer, light, or dark.
- You can set up the board and start it with one short word.
- If a project folder is not trusted yet, the board asks you in a box in the middle of the screen instead of failing.
- A card that Claude works on shows a short summary on the left side of its window. If helpers are working on it, you see a list of them.
- Cards that just finished go on top of the Review column.
- When Claude is stuck waiting, the board tells you why instead of guessing.
- The Move to done button hides while Claude still has work to do on the card.

## 2026-09-23

- You can paste pictures into cards and replies. Claude can show pictures on the card too.
- You can open any project, not just one.
- The card window is bigger and fills the screen, with two sides. It has an X button to close it.
- Click a picture to see it big.
- A text size menu lets you make the words bigger or smaller.
- The + Add task button opens the full card window.
- Cards in Review that you have not read yet stand out.
- Each card has a colored dot that shows how important it is.
- You can pick which Claude to use when you send a card. The picker names the usual one.
- You can ask Claude to split a big job into smaller parts, with helpers for each part.
- When you reply on a card, Claude always answers on the card.
- New cards show up at the top of their column.
- A card is locked once you send it to Claude, so it does not change while Claude works.
- Cards move to Review when Claude is done, even if Claude looked stuck.
- Your message shows up right away with a little spinning wheel, then a check mark. The reply box is taller and hides once you send.
- The Send to Claude and Delete buttons moved to the left side of the card window.

## 2026-09-22

- There is a new board with columns of cards. A card can hold smaller cards, and you can fold them away.
- A Send to Claude button lets Claude work on a card. The card moves to In Progress right away.
- Claude writes what it did on the card, and tells you when it needs you.
