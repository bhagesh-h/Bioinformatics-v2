# Troubleshooting

**`start.sh` says Docker is not running**: open Docker Desktop and wait until
it is running (on Linux: `sudo systemctl start docker`), then try again.

**`docker: permission denied`**: add yourself to the `docker` group
(`sudo usermod -aG docker $USER`, then log out and in), or use `sudo`.

**"The data folder is read-only"**: the lesson wants to download something. Put
`DATA_RW=1` in front of the command.

**"checksum is ..., expected ..."**: the file on the server has changed, or the
download was cut off. Delete the file in the data folder and try again. If the
message stays, the server has a new version.

**A download fails**: the servers of public databases are sometimes busy. Wait
and try again. Files that are already there are not downloaded twice.

**The image cannot be built**: read `env/logs/NAME.log`.

**A lesson stops without a message**: probably it needed more memory than it was
allowed. The top of the lesson says how much it needs. Set the limit with
`MEM=16g`.

**A number in the text does not match my output**: another version of a program
can give slightly different numbers. The versions used here are in
`env/versions/`.

**I changed a lesson and want the original back**:
`git checkout -- <path to the lesson>`.
