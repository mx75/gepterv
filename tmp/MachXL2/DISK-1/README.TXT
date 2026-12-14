MACHXL 2.1

Contents of this Directory Path
-------------------------------
This path contains AMD's MACH-XL V 2.1 Development Software.

Installation
------------
MS-DOS Program / Compressed

To install, please copy the needed files from the CD-ROM to diskettes (3),

and then type for DISK1

drive[:]INSTALL

to install from the diskette(s) to your harddisk in a fixed subdirectory.

Please wait for the MACHXL screen to appear and press any key to proceed
with the installation and respond to solicited choices.

Installation from B drive is identical, with A in the above procedure
replaced by B.

See chapter 1 of the MACHXL Software User's Guide for detailed instructions
on installing and configuring MACHXL software.

MACHXL software is supported under DOS 5 and DOS 6 and as a DOS application
under Windows and WINDOWS NT operating systems. See WIN31.DOC in the
..\MACHXL\DOC directory for a procedure to create a WINDOWS icon for
MACHXL. Eight megabytes or more of extended memory is recommended.

If you choose to keep one or more older versions of MACHXL on your system,
be sure that the new version is installed in a separate directory. If, in
addition, you choose to inhibit automatic update of autoexec.bat and
config.sys, then you must perform the update manually BEFORE your first
invocation of the new MACHXL version. Failure to do so, may corrupt several
key files and thereby result in spurious operation of MACHXL.

Parallel Port for programming JTAG devices via cable.

The JTAG download cable cannot be used with some software keys.

Remove all software keys from your PC's parallel port to which you connect
the JTAG cable. Attach the other end to the 10-pin header on your JTAG
circuit board (see the MACHPRO document ).

Notes
-----
SET MACHXL=C:\MACHXL\

You can also add this subdirectory to the PATH statement in your
AUTOEXEC.BAT file to be able to execute MACHPRO from any subdirectory.
If you choose not to add it, then you will have to be in the MACHXL\EXE
subdirectory to invoke the program.

Documentation
-------------
The original manual is supplied in /MXL_DOC (400 pages !).

A complete language reference is supplied with PALasm, which can be found in
the \PALasm directory on this CD-ROM : PAL_DOC.PDF. Use Acrobat(TM) READER to
view and print this documentation and or the manuals in /MXL_DOC.

You may also refer to \MACH_XL2\MXL_DOC\*.PDF for more information about the
PALasm language and how to operate MACH-XL2 V 2.1 and it's menus.

