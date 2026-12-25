# Starting the notebooks

```bash
bash start.sh             # the list of all lessons
bash start.sh 14b         # run lesson 14b from start to end, then open its page
bash start.sh read 14b    # open the finished page, without running anything
bash start.sh edit 14a    # open a Python lesson in JupyterLab, to change it
```

`start.sh` checks that Docker is running, builds the image of the lesson the
first time, downloads the data of the lesson, and runs it with this folder
mounted, so your work is saved here.

JupyterLab listens on `127.0.0.1` only, so no other computer can reach it. To
stop it, press **Ctrl+C**. An R lesson is changed in any text editor and then run
again.

To read without running anything, use the web site,
<https://bhagesh-h.github.io/Bioinformatics-v2/>.
