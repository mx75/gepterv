#include	<stdio.h>
#include	<stdlib.h>
#include	<string.h>

#define MAX_CFG_LINE 30
#define	MAX_STR_LINE 256

int main(int argc, char **argv){

char	fn_drive[5], fn_dir[256], fn_name[256], fn_ext[5], str_line[MAX_STR_LINE];
char	line_tmp[MAX_STR_LINE], *ptr, *cfg_ptr;
FILE	*log, *cfg;
int		acnt, rpl_cnt;
struct	cfg{
			char cmd[32];
			char rpl[128];
			};
struct cfg rpl[MAX_CFG_LINE];

memset(str_line,0,MAX_STR_LINE-1);
memset(line_tmp,0,MAX_STR_LINE-1);
if ((log=fopen("d:\\temp\\selfcmd.log","a+"))==NULL){
	fprintf(stderr, "Cannot open logfile.\n");
	return(1);
	};
if ((cfg=fopen("d:\\temp\\selfcmd.cfg","a+"))==NULL){
	fprintf(stderr, "Cannot open config file.\n");
	return(1);
	};
acnt=0;
do{
	memset(rpl[acnt].cmd,0,31);
	memset(rpl[acnt].rpl,0,127);
	}while(++acnt<MAX_CFG_LINE);
acnt=0;
do{
	cfg_ptr=fgets(line_tmp,MAX_STR_LINE-1,cfg);
	if(line_tmp[strlen(line_tmp)-1]=='\n'){
		line_tmp[strlen(line_tmp)-1]=0;
		}
	if(cfg_ptr!=NULL){
		ptr=strtok(line_tmp," ");
		if (ptr){
			strcpy(rpl[acnt].cmd,ptr);
//			printf("%s: ", ptr);
			}
		ptr = strtok(NULL, " ");
		if (ptr){
			strcpy(rpl[acnt].rpl,ptr);
//			printf("%s\n", ptr);
			}
		}
	else{
		break;
		}
	}while(cfg_ptr!=NULL && ++acnt<MAX_CFG_LINE);
_splitpath(*argv, fn_drive, fn_dir, fn_name, fn_ext);
rpl_cnt=-1;
for(acnt=0;acnt<MAX_CFG_LINE;acnt++){
	if(strlen(rpl[acnt].cmd)==0){
		break;
		}
	if(stricmp(rpl[acnt].cmd,fn_name)==0){
		rpl_cnt=acnt;
		break;
		}
	}
if( rpl_cnt==-1 ){
	fprintf(stdout,"Command not found in cfg file.\n");
	}
else{
	fprintf(stdout,"Replace: %s => %s\n",rpl[acnt].cmd, rpl[acnt].rpl);
	}
//printf("Main program: %s, drive: %s, dir: %s, name: %s, ext: %s\n",argv[0], fn_drive, fn_dir, fn_name, fn_ext);
//strcpy(str_line," ");
memset(str_line,0,MAX_STR_LINE-1);
for(acnt=0;acnt<argc;acnt++){
	if(acnt>0){
		strcat(str_line," ");
		}
	if(rpl_cnt==-1 || acnt>0){
		strcat(str_line,argv[acnt]);
		}
	else{
		strcat(str_line,rpl[rpl_cnt].rpl);
		}
	}
//printf("Argument(s) line: %s\n",str_line);
//strcat(str_line,"\n");
if(rpl_cnt==-1){
	fprintf(log, "#%s\n",str_line);
	}
else{
	fprintf(log, "%s\n",str_line);
	}
fclose(cfg);
fclose(log);
if(rpl_cnt!=-1){
	system(str_line);
	}
return(0);
}