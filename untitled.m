[filename, filepath] = uigetfile('*.rfd; *.dat; *.bin', 'Select the URI RF file');
if filename == 0
   return;
end
UserInput = [];
UserInput.filename = filename;
UserInput.filepath = filepath;
disp(strcat(UserInput.filepath, UserInput.filename))
clear filename filepath
FileHeader = URIfileheader(UserInput);