!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
!!!                            READ THIS!!!                             !!!
!!!                                                                     !!!
!!!    MACHXL 5.3 (MINC core v3.8) supports the following new MACH CPLD !!!
!!!    from AMD...                                                      !!!
!!!                                                                     !!!
!!!                             MACH221SP                               !!!
!!!                                                                     !!!
!!!     Prior to committing a design to production, check with          !!!
!!!   technical support for the status of uncertified software support. !!!
!!!   This version of MACHXL has several differences from previous      !!!
!!!   versions of the product. Please read this entire document BEFORE  !!!
!!!   installing the product!						!!!
!!!									!!!
!!!   For the list of other supported devices, please refer to the	!!!
!!!   online help for devices, DEVS.HLP (Windows help file) in your	!!!
!!!   MACHXL 5.3 directory.						!!!
!!!									!!!
!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

-----------------
Table Of Contents
-----------------
   0.  Important Information for MACHXL 5.3 (MINC core v3.8)
   1.  About Version 5.3 (MINC core v3.8)
   2.  Installation Notes
   3.  Product Upgrades
   4.  Tips And Hints
   5.  Problems And Solutions
   6.  Frequently Asked Questions
   7.  Technical Support

--------------------------------------------------------
0. IMPORTANT INFORMATION FOR MACHXL 5.3 (MINC core v3.8)
--------------------------------------------------------

1.  The version numbers displayed in the Build Output window reflect the 
    MINC core tools version number, NOT the MACHXL version number. For
    MACHXL version 5.3, the MINC core version is 3.8. This is not an
    error, because it documents the correct MINC core version used, even 
    though MACHXL's version number does not match.

2.  Supported operating systems for this release are Windows 95 and 
    Windows NT (version 3.51 or later).  Windows 3.1 is NOT supported.

3.  Support for the MACH1-4 devices has been changed.  This change is in
    the names of hidden logic used in the pi file (SHADOW_OF, UNARY_OF,
    BURIED_OF) and is not backward compatible with previous versions of 
    MACHXL.  Refer to Section 5, Problems and Solutions, for more info.

4.  The static timing report format has changed from MACHXL 5.0, please
    refer to the on-line help for a description of this report if there
    are portions which are not clear.

5.  The minimum RAM requirement is specified as 16MB.  This is suitable 
    for smaller designs.  However, larger designs require 32MB or more.

6.  In previous releases the fitter for the MV320, MV384 and MV512
    devices produced a fuse map error when the fitter used a rip-up and
    reroute algorithm. The directional fuses for the level three switch
    matrix was not being initialized correctly. This problem has been
    resolved in this release, which now initializes the L3 directional
    fuses correctly.

7.  The device utilization message may contain garbage characters between 
    the utilization numbers and the word 'utilization' in the .rpt file.
    For example: Device: MACH465 @100% utilization
     appears as: Device: MACH465 @1002169891820tilization

    Also, the Device Set and Reset utilization calculation is incorrect.
    For example:
      INFO : Set OR Reset      104         256         40.63
      ERROR: Set AND Reset     104          16        650.00  <-- incorrect

    These are known bugs, and will be corrected in a future version.

8.  There are two conditions in which invalid error messages are produced.
    These two conditions only occur when the effort is set to 4 or less
    in the PI file. We recommend that you do NOT set the effort level,
    due to the fact that if this parameter is not set in the PI file,
    the software will use an intelligent algorithm to default this
    parameter based upon the design density and device capacity.

    The first condition which will result in an invalid Partition Failure
    error message is relative to signal capacity limits as seen below:

        Partition S2;   Group-type FIXED_GROUP;
           1 Clocks;   1 Enables;   1 Register Sets
            11 Functions
               ...
            52 Signals
               ...

    ERROR:  This partition violated limits on the following resources:
                SIGNAL CAPACITY


    The second condition which will result in an invalid Partition Failure
    error message is relative to grouping, as seen below:

    PARTITIONER REPORT:

        Notes: '@' flags nodes with fanouts within partition group.
               '#' flags nodes with fanouts beyond partition group.

        Partition S1Ba; Group-type FIXED_GROUP;
           1 Clocks;   1 Enables;   1 Register Sets
            12 Functions
               ...
            32 Signals
               ...

        Partition S1Bb; Group-type FIXED_GROUP;
           1 Clocks;   0 Enables;   1 Register Sets
            1 Functions
               ...
            4 Signals
               ...

        Partition S1Bc; ...

    ERROR: Could not reach target of 4 partition groups
    ERROR: 6 partition groups used.

    If you encounter one of these, try removing or increasing the effort 
    level in your PI file. If that fails, contact Technical Support.
    
-------------------------------------
1. About Version 5.3 (MINC core v3.8)
-------------------------------------

The following is included in the MACHXL 5.3 package
(items marked with (*) may not be included in all
configurations):

   1.  User Registration FAX Back form
   2.  MACHXL 3.0 Software User's Guide (*)
   3.  MACHXL 3.0 Tutorial (*)
   4.  MACHXL 5.0 User's Guide Addendum (*)
   5.  MACHXL 5.3 Software Disks (6), or CDRom
   6.  MACHXL 5.3 Security Lock and Authorization codes (*)
   7.  MACHXL Option/Upgrade Brochure.
   8.  License Agreement

After unpacking the MACHXL 5.3 package, you should:
   1.  Fill out and return the registration form.
   2.  Print this Readme.txt.
   3.  Install the security lock onto your parallel port.
   4.  Install the software.
   5.  Review the tutorial.


---------------------
2. Installation Notes
---------------------

Installing MACHXL 5.3:
----------------------

Things to note BEFORE you install.
----------------------------------

MACHXL is designed to have only one version installed on one computer
at a time.  If you desire to maintain MACHXL 5.3 on your hard disk
AND have MACHXL 5.2 be installed, you may follow the steps listed
in the "Keeping More Than One Release Around" portion of Section 4, 
Tips and Hints, in this readme file.  

Note: Multiple versions on the same computer is NOT SUPPORTED!

DO NOT install MACHXL 5.3 over a previous version of MACHXL.
The system is completely different for version 5.3, and many 
files will needlessly waste space.  Also, you will have no way 
of running the old version.
   
Again, installation and usage of more than a single version of MACHXL
on a given machine is NOT SUPPORTED.

If you don't have at least 40 Megabytes of free disk space, you will
be warned that you don't have enough space to install MACHXL 5.3.
This is not necessarily the case.  In order to determine whether
you really do have enough space:
  1. Run chkdsk on the drive on which you wish to install MACHXL.
  2. Examine the report.  If your cluster size (the number of bytes
     in each allocation unit) is 8k or less, you should be able to
     safely install in 30meg to 35meg.  If you have 16k or more
     per cluster, you will not be able to install on that drive 
     until you free some disk space.

If you do not have enough space, you can either select Compact
installation which will only install the components required to
execute MACHXL, or you may choose Custom to install the components
you wish.

You CANNOT install MACHXL 5.3 manually; you must use the provided
setup program because the files are compressed in a proprietary
format to reduce the number of disk changes required, and reduce
the cost of making MACHXL 5.3 available to you.

Users of MACHXL versions prior to 5.0 must remove the MINC_PATH 
environment variable.  This is now handled using the 
Settings->Options->System Interface: Tools Directory option.

Installing MACHXL 5.3 
---------------------

Depending on how you received your MACHXL 5.3 release, you have
either: a set of 6 floppy disks, or 6 disk image directories on
your hard drive or a CDRom.

To install MACHXL 5.3 on Windows 95 or Win NT from disk image files 
or a CDRom drive:
   1.  Select File|Run from the Program Manager, or Start|Run... 
       from the Win95/NT4.0 Taskbar,
   2.  Type D:\Install_MachXL in the Command Line,
   3.  Click OK, and
   4.  Follow the Installation Program instructions.  
             
To install MACHXL 5.3 on Windows 95 from floppy disks:
   Either:
   1.  Select Settings|Contro1 Panel,
   2.  Select Add/Remove Software,
   3.  Click on Install...,
   4.  Insert disk 1, and click Next,
   5.  Click Finish, and
   6.  Follow the Installation Program instructions.

   Or:
   1.  Insert Disk 1 into Drive A,
   2.  Select Start|Run from the Taskbar, 
   3.  Type A:\setup in the Command Line,
   4.  Click OK, and
   5.  Follow the Installation Program instructions.
   

To install MACHXL 5.3 On Windows NT from floppy disks.
MACHXL 5.3 does NOT work with versions of Windows NT prior to 3.51.

To install MACHXL 5.3 on Windows NT (3.51 or greater):
   1.  Insert Disk 1 into Drive A,
   2.  Select File|Run from the Program Manager,
   3.  Type A:\setup in the Command Line,
   4.  Click on the OK button, and
   5.  Follow the Installation Program instructions.
   
After the installation program is complete, you MUST reinstall the 
Rainbow Driver (check with your System Administrator to see if this 
has already been done).
   
To install the Rainbow Driver on NT 3.51:
   1. Ensure that you have Administrative Level access to the
      machine on which you will install the locking driver.
      If you do not have administrative access, you will not
      be permitted to install the Rainbow driver.
   2. Select the "Drivers" icon within Control Panel.
   3. Click the "Add..." button and select "Add Unlisted or 
      Updated", then click the "OK" button.
   4. In the directory dialog, enter the installation path for 
      MACHXL 5.3 followed by "\Rainbow". For example, if MACHXL 
      was installed in: 
            "C:\MACHXL50"
      you would enter:
            "C:\MACHXL50\RAINBOW"
      Optionally, you may click "Browse..." and select the 
      directory in the Browse dialog.
   5. Follow the instructions presented.
      See rainbow\readme.doc for further information.

To install the Rainbow Driver on NT 4.0:
   1. Select Settings|Control Panel, 
   2. Select Multimedia,
   3. Select the Devices tab,
   4. Click Add...,
   5. Select "Unlisted or Updated Driver",
   6. Click OK,
   7. Type C:\MACHXL53\RAINBOW and click OK, 
      Optionally, you may click "Browse..." and select the 
      directory in the Browse dialog and click OK, and
   8. Follow the instructions presented.
      See rainbow\readme.doc for further information.
   
Users of MACHXL versions prior to 5.0 MUST remove the MINC_PATH 
environment variable.  This is now handled using the 
Settings->Options->System Interface: Tools Directory option.
If you do not, you will not be able to use MACHXL 5.3 under
Windows NT.   

-------------------
3. Product Upgrades
-------------------

MACHXL can be upgraded to add features like...
       M5 Device Support,
       Schematic Entry,
       Automatic Device Selection
       Automatic Partitioning
       Standard Timing Models
       Slack Analysis

To upgrade MACHXL 5.3 to any of the products offered in the
Upgrade Brochure, call or fax MINC today:
 
       MINC Incorporated
       6755 Earl Drive
       Colorado Springs, Colorado 80918 USA
       email: machxl@minc.com
       U.S.:  1-800-755-3742
       (Outside U.S.: +1-719-590-1155)
       Fax:   +1-719-590-7330


-----------------
4. Tips And Hints
-----------------

Keeping More Than One Release Around:
-------------------------------------

MACHXL is designed to have a single installation on one machine.  There
is a single reference to the location of MACHXL in the registry.  Because
of this, it is not easy to maintain two different menu system versions.

Therefore, if you choose to follow any of the steps in this section and
you encounter difficulty, you are on your own! Again, running more than
a single version of MACHXL on one machine is NOT SUPPORTED IN ANY WAY.

To understand how to circumvent the design intentions of MACHXL, you
must first understand some things about the design. MACHXL stores
setting information in the system registry. This is done using a key
mechanism to group information much like the directory structure on your
hard disk. MACHXL determines which key to use by examining the name of
the executing program (itself) and locating the registry key which
matches. If no match is found, a new set of registry entries is created,
and execution continues using this new key. There are numerous possible
problems, and this is UNTESTED (it seems to work alright, but it has not
undergone, and probably never will undergo, extensive Quality Assurance
testing to verify that all of the various possibilities don't break
something).

One example of something that *WILL* break the software (even command
line execution!) is using a space or period in the path to the core
tools (PLComp, PLOpt, etc.). This is why the default installation does
not suggest "C:\Program Files\MACHXL 5.3" as the install path. This is a
limitation of the core tools and not the user interface.

So, you can cause MACHXL to be unaware of other versions by changing the
executable name. However, when you do this, MACHXL will note that you
have modified the product in an unsupported way. This is both for your
protection, as well as to prevent problem reports (should you encounter
difficulties) from being classified as real problems -- see the above
note about Quality Assurance testing. To qualify as a "Real Problem" the
problem must at least be identified in a TEST ENVIRONMENT, be
REPRODUCIBLE, and OCCUR IN A STANDARD CONFIGURATION (i.e., file names
aren't changed).

You can tell if the version you are running has been modified by looking
at the Help|About MACHXL screen. If the program has been modified, this
screen will contain a note stating this and informing you that the
software is NO LONGER SUPPORTED. This protects you because once this is
done, it can be very difficult to identify what has happened (unless, of
course, you made the changes yourself and happen to remember doing so
six months afterward, etc.). If you don't know that the software has been
modified, it can be extremely difficult for you to know why something has 
broken if it does, indeed break.

Example:

    Let's say you have successfully performed a Typical installation in
    the default directory (C:\MACHXL53). You also have version 5.2 in
    the default directory (C:\MACHXL50). For this example we'll assume
    that you are using Windows NT 4.0 (but Windows 95 is very similar).

    To make MACHXL 5.3 unaware of the settings in MACHXL 5.2:

    1. Rename the MACHXL 5.3 executable:

        c:> ren C:\MACHXL53\MACHXL.EXE "C:\MACHXL53\MACHXL 5.3.EXE"
        
        Note: The quotes are *required* in the second name because of
        the space in the file name.

    2. Edit the MACHXL 5.3 icon installed by the setup program (either
       the shortcut in Windows 95 or NT 4.0, or the Program Manager icon
       for NT 3.51) by clicking the icon ONCE, and then pressing Alt+Enter.
       This will display the properties for that icon.

    3. Select the 'Shortcut' tab, and change the name of the executable
       to the new name you have specified in step 1, above.

    4. Click on OK.

    When you double click on the icon it should now start MACHXL 5.3,
    and when you click on the MACHXL 5.2 icon it should still run the
    old version (MACHXL 5.2).

    VERIFY YOUR CHANGE! To do this, run each version and check in
    "Settings|Options|System Interface" to see that the "Tools
    Directory" field matches for each program! If it doesn't, it is very
    unlikely that *anything* will work.

    If you make a mistake, you will probably have to remove the registry
    section and re-run the program. Refer to the Problems and Solutions
    section, the topic about moving MACHXL, later in this document for
    more information about how to do this.

One more time. THIS PROCEDURE IS UNSUPPORTED. Please do NOT call with
problem reports if you have a warning in your Help|About MACHXL
screen.

More Information on Failures to Fit M5 devices
----------------------------------------------

    The report files for M5 devices have been enhanced over what was available
    in the MACHXL 5.0 release.  If you constrain your design to fit into a
    single device (by selecting "Device, Parameters, Constraints, Number of
    Devices: 1") then statistical information on the design requirements as
    they match up with the M5 device resources will be added to the report
    file.  This information can indicate when an ERROR condition occurs which
    prevents a fit.  It can also indicate WARN conditions when design
    requirements are likely to be stopping a solution from being found. 
    Finally, it presents INFO conditions that indicate design/device resource
    usage.  This information can be used as a guide for debugging designs that
    fail to fit into M5 devices.

More Information on using the MACH SP devices
---------------------------------------------
    There is a defect in MACHXL 5.3 which allows selection of a MACH131SP fitter
    template.  Selecting this template will add no additional devices
    for the fitter to consider.  In fact, selecting only the MACH131SP
    template will result in a failure to fit.  This is because there are
    currently no devices within the MACH131SP fitter template.  There
    are MACH131SP devices, but they exist as a subset of the MACH131
    fitter template and are selected during fuse map creation, not
    during partitioning.

    The following is an overview of the SP device support for AMD within
    MACHXL.

    The MACH131 fitter template covers all packaging and speed grade
    options for the MACH131 devices.  It also covers all packaging and
    speed grade options for the MACH131SP-based devices.  The MACH131 and
    MACH131SP devices are not pin compatible because the packages have
    different pin counts, but they are I/O and Jedec map compatible so
    they use the same fitter template.

    The MACH111 fitter template covers all packaging and speed grade
    options for the MACH111 devices.  It does not cover any packaging and
    speed grade options for the MACH111SP-based devices.  The MACH111 and
    MACH111SP devices are not I/O and Jedec map compatible so they
    cannot use the same fitter template. This is because the SP
    programming pins consume 4 of the dedicated input pins on the
    MACH111 device.  Therefore, a design may fit into the MACH111 and
    not fit into the MACH111SP, so the MACH111 and MACH111SP require
    different fitter templates.  The following design is an example of
    one that can fit into a MACH111, but not a MACH111SP and illustrates
    why these devices need different fitter templates...

         OUTPUT Q[32]; INPUT I[6];
         IF I=111111b THEN Q=[Q[30..0],Q[31]]; ELSE Q=1b; END IF;
   
    For similar reasons, the MACH211 and MACH211SP devices require
    different fitter templates for 44-pin devices but the MACH231SP
    devices are a subset of the MACH231 devices.

Report File
-----------

    The contents of the report file for MACH 1-4 devices have changed. The
    following are additions to the report file.

    a. Fanout Table: This table indicates the routing of signals through the 
       devices.

    b. Block Configuration Table: This table illustrates the configuration 
       of a Pal block in the device.



Modgen Static Timing Report
---------------------------

    Condensed Report

    Following each path in the condensed report is a new description
    field which contains additional information about how the delay
    was calculated as follows:


    a. Which device data-book timing characters were used to 
       compute the path.

    b. The product-term adder delay, if applicable. 

    c. For paths to registers, an indication of the registers clock type,
       asynchronous or pin.

    d. The number of device passes for the path, if more than 
       one. 

    Verbose report

    The verbose timing report now includes the related design 
    equations following each path listed. 


    General Timing Report

    The timing report now contains a listing of the databook 
    timing characteristics and associated delay values for the
    device(s) being modeled. 

Tips for MACHXL 5.3:
--------------------
   1. When you open a design MACHXL 5.3 displays an icon to
      give you control over the MACHXL Project File (.mpf) 
      and to determine the current active user design. A
      project file is automatically created (iconized) when 
      any design file is accessed.  

   2. A stand alone text editor has been provided with MACHXL 5.3. 
      Since it is an independent Windows application, once it 
      is invoked, MACHXL 5.3 has no control over it.  Thus, 
      when you exit MACHXL 5.3, one or more copies of the editor 
      may still be running, and will need to be closed.

   3. Because the MACHXL 5.3 editor is an independent process 
      (see 2. above), you should not run MACHXL 5.3 maximized 
      since the edit window may get hidden behind the main 
      window and appear to be lost.

   4. While a Build process is running, the only actions that 
      MACHXL 5.3 will allow are "Halt" and "Abort".  Halting 
      the process will let you choose any Solutions which may 
      exist at the time the build process was halted. Aborting 
      the build process stops processing and returns you to the 
      MACHXL Main Window; you will not be given the opportunity 
      to select solutions or continue processing, and part of 
      the build may be lost (the part running when you aborted).

   5. Fitter Reports can be generated ONLY for MACH and M5 devices, 
      NOT simple PLDs.  Information about the fit of a design 
      into a PLD is available from the .doc file.

   6. Fitter Reports for MACH designs are generated automatically
      in the basic MACHXL 5.3 product.  If you have a MACHXL 5.3 
      Upgrade product and you select more than one template in 
      Device|Parameters|Templates, Fitter Reports are NOT generated 
      unless you:
         a. Target a specific device in your .pi file, OR
         b. Select "Refit and Generate Report" from the
            Project Menu after choosing a solution.

   7. The "Apply" button in the Device Parameters dialog box
      (Templates, Priorities, and Constraints) is used to save the 
      current selections immediately, but not exit from the Parameters 
      window, while the "OK" button will save all current 
      selections and then exit the window. The same holds true for
      all dialog boxes in MACHXL which contain tabs.
    
   8. Some customers dislike the editor shipped with MACHXL.  You may 
      use any editor you choose in place of the one shipped with MACHXL.  
      One suggestion would be an excellent freeware editor, Programmer's 
      File Editor (PFE).  This editor is not shipped as an alternative 
      with MACHXL currently because it is distributed freely, and as 
      such has legal restrictions placed upon any distribution of the 
      editor with commercial products.  You may find that it corrects  
      many of the problems you might encounter with UltraEdit. If you 
      have access to the Internet, PFE can be downloaded from the 
      author's homepage, which can be found at:
      
         http://www.lancs.ac.uk/people/cpaap/pfe

Running from the Command Line
-----------------------------

Refer to the Word file cmdline.doc
         

Tips for PDS2DSL Translator:
-----------------------------
   1. Your PDS file MUST compile cleanly under MACHXL 2.0 before 
      translation using PDS2DSL.

   2. Unlike the MACHXL 2.0 Simulator, the MACHXL 5.3 Simulator 
      does not "apply" successive SET values to logic input pins 
      until a clock is provided.  As a result, registered logic 
      may not be initialized properly in translated MACHXL 2.0 
      designs.  To eliminate this possibility, make sure resets 
      are applied to logic inputs, clock the register, then
      remove the reset in the STM file. (Also check that the 
      pin/node declarations have proper reset_by and preset_by 
      declarations.)


-------------------------
5. Problems and Solutions
-------------------------

   Problem:  MACHXL gives an Authorization error under Windows NT 4.0.
             This problem does not occur with earlier versions of Windows 
             NT.  The error message "Missing Key or bad authorization file" 
             is displayed even though the authorization file is correct and 
             the hardware lock is in place.  
   Solution: Reinstall the Rainbow driver EVEN IF YOU ALREADY HAVE THE DRIVER
             INSTALLED. See Section 2, "Installation Notes", for this 
             procedure.

   Problem:  When fitting a MACH1-4 device with a pi file from a previous
             release, the software fails to fit and generates an error.
   Solution: Convert references to internal logic (SHADOW_OF_XXX, 
             BURIED_OF_XXX) to the new syntax "MACROCELL_XXX" and convert
             references to input registers (UNARY_OF_XXX) to the new
             syntax "IN_REG_XXX".  A complete cross reference guide is
             available in the MACHXL 5.3 on-line help.  The quickest way
             to access this cross reference is to select 'Help|Index' 
             from the MACHXL menu and then search for the package type
             being used (44-pin or 68-pin or 84-pin).  This will open up
             the help screen listing the pin names in that package.  At
             the bottom of each of these sections is a selection to 
             provide the cross reference from the previous QFP package
             types.  If there is a problem caused by this incompatibility
             between versions of MACHXL, contact technical support.

   Problem:  Registered logic may not be initialized properly in
             translated MACHXL 2.0 designs, since the MACHXL 5.3
             Simulator does not "apply" successive SET values to
             logic input pins until a clock is provided.  
   Solution: Make sure resets are applied to logic inputs, clock
             the register, then remove the reset in the STM file.
             (Also check that the pin/node declarations have 
             proper reset_by and preset_by declarations.)

             For Example:
             (This is the 3COUNT_D.PDS example from MACHXL 2.0,
             the "set" and "clockf" commands in lowercase have 
             been added to the following translated output to fix
             this problem).

             ---------------------------------------------
             " Translated by PDS2DSL v2.01.01 (08/23/1995)
 
             MACRO CHECK SET;
             MACRO IMPLICIT_CLOCK CLOCKF;
             MACRO OUTPUT_CLEAR SET;

             SYSTEM_TEST;
                STEP 1ns;
                VAR X$;

                set RST$=0,  ENABLE$=0;
                clockf CLK$;

                SET RST$ = 1, ENABLE$ = 1;
                clockf CLK$;
                SET RST$ = 0;
                clockf CLK$;

                IMPLICIT_CLOCK;
                CHECK B$2 = 0, B$1 = 0, B$0 = 0;
                OUTPUT_CLEAR [B$2, B$1, B$0] = .S.;
                FOR X$ = 1 TO 10 DO
                    CLOCKF CLK$;
                END FOR;
                CHECK B$2 = 0, B$1 = 1, B$0 = 0;
                OUTPUT_CLEAR [B$2, B$1, B$0] = .S.;

                " >00049: 
                " >00050: TRACE_OFF
             END SYSTEM_TEST;
                " >00051: 
                " >00052: 
                " >00053: ;
             ---------------------------------------------

   Problem:  You get an "Out of Memory" error in Compile.
   Solution: Decrease the value of the "Compiler Equations
             Size Limit" in the Settings/Options/Build window.

   Problem:  Automatic Device Partitioning (available as an 
             optional upgrade) does not find multiple device 
             solutions when only a single template is selected.
   Solution: Delete the "pifiles" subdirectory in the MINC_PATH
             directory.

   Problem:  You moved MACHXL from the directory in which it was
             initially installed.  Now every time you run MACHXL
             the program reports that the MINC_PATH environment
             variable is set incorrectly, and you can't get in
             to change the tools path.
   Solution: On Windows NT (3.51 or 4.0), use the registry editor 
             (\WINNT35\SYSTEM32\REGEDT32.EXE)and change:


             HKEY_CURRENT_USER     
              |                    
              --Software           
                 |                 
                 --MINC            
                    |                 
                    --3.8A
                       |
                       -- MACHXL      |
                           |          |
                           -- Files   | MINC_PATH:REG_SZ:C:\MACHXL53
                                 
             Once you reach Files, you should see MINC_PATH... on 
             the right hand side of the display.  Double click on 
             this line, and a dialog should be displayed that allows 
             you to change the value associated with MINC_PATH.
             Enter your new path in the place that shows the directory
             in which you installed MACHXL.
             Click OK.
             Close the registry editor.
             MACHXL should now work correctly.
             
             On Windows 95, the solution is the same as for
             Windows NT, but the registry editor is named
             "\Windows\REGEDIT.EXE".

-----------------------------
6. Frequently Asked Questions (FAQ)
-----------------------------

FAQ for MACHXL 5.3:
-----------------

   Q. Can I run MACHXL 5.3 from DOS?
   A. No, MACHXL 5.3 is a Windows program. However, you can run 
      the individual tools from a command line prompt because a 
      Win95/NT DOS prompt is not a real DOS prompt (DOS is
      emulated in Win95 and Win NT). To do this, open a DOS Prompt 
      and then type: 
          set MINC_PATH=<path>
      where <path> is the directory in which the tools reside 
      (e.g., C:\MACHXL53).  You may then run the core tools from 
      that command line.

   Q. What should I do with MACHXL 2.0 programs?
   A. Keep them on your disk if possible. You can still use MACHXL 
      2.0 for fitting many MACH designs as an alternate path. 
      Retaining existing pinouts on previous fitted designs is
      also a significant value.

   Q. Can I disassemble designs created by MACHXL 5.3 to MACHXL 
      2.0 syntax?
   A. Yes. You need to use part types supported by MACHXL 2.0.  
      You also need to edit the Jedec files to change the NOTE
      fields to be the same as the old data format:
  
            new:    NOTE   (XYZ) : 3;
            old:    NOTE PINS XYZ:3;

      You can do this with a text editor that allows global
      substitutions of the ( & ) characters (remove them), 
      replace all "NOTE " with "NOTE PINS", and finally remove
      node references.

      The MACHXL 2.0 menu will then allow a disassembly using
      the RUN, OTHER, DISASSEMBLE from JEDEC command. You will
      need to create a dummy design with CHIP statement of the
      desired part type.


FAQ for PDS2DSL Translator:
-----------------------------

   Q. How should I use the PDS2DSL translator?
   A. It is intended for a one-time translation of previous 
      clean MACHXL 2.0 designs (ones that have compiled without
      errors). Once translated you should begin to design with
      the DSL language, retaining the old design file for
      back-up purposes only.

   Q. What language constructs will be successfully translated?
   A. Most user logic designs created with boolean equations, IF
      and CASE expressions, and simulation vector sets. Existing
      pinouts and user comments will also be retained.

   Q. What language constructs will NOT be translated?
   A. The following are currently unsupported in PDS2DSL:

      1. State machine designs:

         A work-around is to:
            a. Create a new design file with just the state
               machine in it. 
            b. Compile it with MACHXL v2.0. 
            c. Disassemble the intermediate TRE file to 
               generate a PL2 file of the logic equivalent
               in Boolean equations.
            d. Translate that to a MINC source file.
            e. Merge it in with the other translated logic.

      2. Complicated expressions of vector comparisons within
         boolean functions:

         if ((A[0..2]=3) * RAS + CAS) then begin ... end

         A work-around is to manually edit the equation to remove
         the complex expression:

         if (A[0..2]=3) then begin if (RAS) then begin ... end end
         if (CAS) then begin ... end

      3. Simulation sequencing control based on signal
         expressions:

            while ( /BIT3 * /BIT2 ) do begin ... end
            if ( A[0..2] <= 3 ) then begin ... end

         There is no direct workaround - MINC's simulator has no 
         equivalent function.

      4. Node pre-placements:

                NODE 123 CAS

         There is no direct work-around: Node pre-placements
         negatively impact fitting success.

      5. Repeated SETF vectors:

         The MACHXL 2.0 simulator modeled repeated SETF commands
         by allowing logic changes to ripple thru the logic to 
         outputs. The 5.3 simulator only evaluates outputs when
         registers are clocked, so repeated SETF's require CLOCKF
         between them for full logic evaluation (especially 
         register reset or preset).

      6. Register Initialization:

         The MACHXL 2.0 simulator modeled the register
         initialization of the device from power-up. The user 
         must manually initialize registers, so the 5.3 simulator
         can get the correct simulation results. This can be done
         with an asynch reset_by signal applied to the design and
         activated in the first vectors or by an INITIAL_TO
         command in the STM file.

   Q. What can I do to improve fitting success with translated
      designs?
   A. The MINC 5.3 fitter uses different algorithms than
      previous MACH fitters. Overly constraining it with an
      existing pinout generated by previous MACH fitters puts
      it at a disadvantage. The translator attempts to give it
      added flexibility by floating the nodes, but for highly
      utilized designs, better fitting success is obtained by
      floating the pins, running the MINC fitter & then locking
      them before re-fitting.  You can float the pins in the .pi 
      file by using the constructs COMP_OFF & COMP_ON to select 
      certain pins that may be disturbing the fitting process.

      Once the design has been fitted, you can use the "ReFit and
      Generate Report" option in the Project menu pull-down to
      check the re-fitting with MINC generated pinouts.

 
--------------------
7. Technical Support
--------------------

Technical support is available through AMD by calling:

Toll Free:
   USA        (800) 222-9323
   FRANCE     0590-8621
   GERMANY    089 450 53199
   ITALY      1678-77224

Or:
   USA        (408) 749-5703
   JAPAN      (03)-3346-7600
   UK/EUROPE  44-(1)256-811101














