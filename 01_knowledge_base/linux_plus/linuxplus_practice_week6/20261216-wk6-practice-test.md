# Week 6 Practice Text 20261216

Alright, Rehanna! Let's kick off Week 6. You’ve put in the work for Weeks
1–5, and now it’s time to sharpen the blade for that Linux+ victory lap. 🫡

Per the Rules of Engagement, before we dive into any practice tests or deep
reviews, we are doing the 2-Minute Drill. Muscle memory fades without reps, and
your fingers need to remember what your brain already knows.

Open up your Kitty terminal. Do not copy-paste. Type these out from memory to
get the gears turning:

1. System Status: Check the current system uptime and load averages.
2. Process Troubleshooting: List the top 3 processes currently consuming the most
   memory.
3. Permissions Check: Display the detailed permissions and ownership of your
   `~/git_repos/devsecops/01_knowledge_base/` directory.

Take a breath, type them out, and let me know what you got (or if you need a
tiny nudge on the syntax). Once that’s done, we’ll tackle our first targeted
practice scenario.

You've got this. Let's move! 💻☬

---

## Answers

1. ❯ uptime
   18:50:35 up 5:09, 1 user, load average: 0.60, 0.60, 0.47

2. top - 18:51:45 up 5:11, 1 user, load average: 0.78, 0.66, 0.51
   Tasks: 368 total, 1 running, 367 sleeping, 0 stopped, 0 zombie
   %Cpu(s): 8.5 us, 1.6 sy, 0.0 ni, 86.7 id, 0.0 wa, 0.0 hi, 3.1 si, 0.0 st
   MiB Mem : 7376.5 total, 376.1 free, 3556.7 used, 3928.0 buff/cache  
   MiB Swap: 4096.0 total, 4095.6 free, 0.4 used. 3819.8 avail Mem

   PID USER PR NI VIRT RES SHR S %CPU %MEM TIME+ COMMAND  
   20961 rlpor 20 0 1450.5g 324128 170928 S 15.9 4.3 1:35.77 brave  
   6826 rlpor 20 0 52.9g 220924 189072 S 8.6 2.9 12:32.35 brave  
   6831 rlpor 20 0 52.5g 157632 129688 S 7.0 2.1 1:04.20 brave

3. The question asked was for my repo `~/git_repos/devsecops/_knowledge_base`
   which has actually been renamed to
   `~/git_repos/linux_sysadmin_os/01_knowledge_base/` so here's the information
   requested:
   ❯ ls -l ~/git_repos/linux_sysadmin_os
   total 28
   drwxrwxr-x 6 rlpor rlpor 4096 Dec 9 02:18 01_knowledge_base

---

## Qwen AI Feedback

Boom. Situational awareness on point. I love that you caught the directory
rename and adapted on the fly. That’s exactly the kind of troubleshooting
mindset that gets you hired.

Let’s break down your drill:

1. System Status:

Nailed it. uptime is quick, dirty, and gives you exactly what you need. Those
load averages (0.60) look healthy for your system.

1. Process Troubleshooting:

You brought out top, which is awesome for interactive monitoring, but it
defaults to sorting by CPU (you'd have to press M to sort by memory). For the
exam and for quick scripting, we want a static snapshot.

Mini-Lesson: We use ps (process status) for this.

Here are your building blocks. Build the command and type it out (no copy-pasting!):

Start with ps

Add flags a (all users), u (user-friendly format), x (include background processes).

Add the sort option for memory in descending order (--sort=-%mem).

Pipe (|) that into head -n 4 (3 processes + 1 header row).

Give that a shot and see how clean the output is!

1. Permissions Check:

Great catch on the new path (linux_sysadmin_os). But here is a classic Linux+ gotcha:

When you ran ls -l ~/git_repos/linux_sysadmin_os, you listed the contents inside
the box. You got the permissions for 01_knowledge_base, but to get the
permissions of the directory itself, you need to tell ls to look at the box, not
inside it.

Fix: Add the -d flag (directory).

Type out: ls -ld ~/git_repos/linux_sysadmin_os/01_knowledge_base/

---

## Trying Mini Lesson from (2)

❯ ps -aux --sort=%mem | head -n 4
SER PID %CPU %MEM VSZ RSS TTY STAT START TIME COMMAND
root 2 0.0 0.0 0 0 ? S 13:40 0:00 [kthreadd]
root 3 0.0 0.0 0 0 ? S 13:40 0:00 [pool_workqueue_release]
root 4 0.0 0.0 0 0 ? I< 13:40 0:00 [kworker/R-rcu_gp]
