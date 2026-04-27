## Libraries
# Main GUI Libraries
import tkinter as tk
from tkinter import messagebox, filedialog

# Misc libraries for app functionality
import random as rand  # randomly generates exit messages
from datetime import datetime  # capture system local time and date
import re  # validates filename when user attempts to save a file
import os  # for file operations

# System associated libraries
from sys import exit  # force close when needed

# Interface main setup
root = tk.Tk()  # loads new window
root.title("PyJot")
root.geometry("700x500")  # Increased window size to prevent UI overlap

# Undo/redo stacks for undoing/redoing actions
undoStack = []
redoStack = []
versionHistory = []  # For version history

# Language support
currentLanguage = "zh"  # Default Chinese
language = {
    "zh": {
        "app_title": "PyJot",
        "save_file": "保存文件",
        "load_file": "打开文件",
        "new_file": "新建文件",
        "help": "帮助",
        "reset_settings": "重置设置",
        "spell_check": "拼写检查",
        "exit": "退出",
        "language": "语言",
        "chinese": "中文",
        "english": "英文",
        "clear": "清空",
        "version_history": "版本历史",
        "file_type": "文件类型",
        "txt_file": "文本文件 (.txt)",
        "md_file": "Markdown文件 (.md)",
        "untitled_file": "未命名文件",
        "get_started": "开始记录吧 :)",
        "exit_confirm": "确定要退出吗？\n\n请确保已保存当前文件。未保存的内容将丢失！",
        "exit_messages": ["我们会想念你的 :(", "很快再见 (?)", "确定要退出吗？", "这么快就要离开了？"],
        "reset_confirm": "确定要重置当前应用设置吗？\n这将重置您的设置并关闭当前会话。\n\n是否继续？",
        "spell_check_warning": "拼写检查发现错误！\n\n以下单词可能拼写有误：",
        "undo_failed": "撤销失败",
        "undo_failed_msg": "无法撤销：没有可撤销的操作！",
        "redo_failed": "重做失败",
        "redo_failed_msg": "无法重做：没有可重做的操作！",
        "file_saved": "文件已保存",
        "file_loaded": "文件已打开",
        "file_not_found": "文件未找到",
        "file_not_found_msg": "您请求的文件不存在或路径不正确。请重试。",
        "file_created": "文件已创建",
        "last_action": "最后操作：",
        "help_title": "帮助",
        "help_content": "文件输入框（GUI 顶部右侧）用于指定文件路径（如果您的文本文件不在当前目录）。\n\n输入框中的文件名（无需扩展名）将用于保存、打开或创建文件（在当前目录中创建）。\n\n\n注意：\n\n撤销/重做功能正在改进中，可能偶尔会出现问题。",
        "select_file": "选择文件",
        "save_as": "另存为",
        "clear_confirm": "确定要清空所有内容吗？\n未保存的内容将丢失！",
        "version_history_title": "版本历史",
        "version_history_empty": "暂无版本历史记录",
        "select_version": "选择要恢复的版本：",
        "restore": "恢复",
        "file_type_filter": "支持的文件类型",
        "encoding_error": "编码错误",
        "encoding_error_msg": "文件编码格式不支持，请确保文件使用UTF-8编码。",
        "undo": "撤销",
        "redo": "重做",
        "all_files": "所有文件",
        "current_file": "当前文件：",
        "no_file": "无"
    },
    "en": {
        "app_title": "PyJot",
        "save_file": "Save File",
        "load_file": "Open File",
        "new_file": "New File",
        "help": "Help",
        "reset_settings": "Reset Settings",
        "spell_check": "Spell Check",
        "exit": "Exit",
        "language": "Language",
        "chinese": "Chinese",
        "english": "English",
        "clear": "Clear",
        "version_history": "Version History",
        "file_type": "File Type",
        "txt_file": "Text File (.txt)",
        "md_file": "Markdown File (.md)",
        "untitled_file": "Untitled file",
        "get_started": "get jotting (hehe) :D",
        "exit_confirm": "Are you sure you want to exit?\n\nBe sure you have saved your current file before closing. Unsaved progress will be lost!!",
        "exit_messages": ["We'll miss you a bunch :(", "See you again soon (?)", "Are you sure you want to exit?", "You leaving already?"],
        "reset_confirm": "Reset current app settings?\nThis will reset your current settings and close your current session.\n\nDo you wish to proceed?",
        "spell_check_warning": "Spell Check Warning!\n\nYou might have misspelled these words:\n\n",
        "undo_failed": "Undo Failed.",
        "undo_failed_msg": "Cannot undo on empty stack: No actions to undo!",
        "redo_failed": "Redo Failed",
        "redo_failed_msg": "Cannot redo on empty stack: No actions to redo!",
        "file_saved": "File Saved",
        "file_loaded": "File Loaded",
        "file_not_found": "File Couldn't Be Found",
        "file_not_found_msg": "The file you requested doesn't exist or has an incorrect path. Try again.",
        "file_created": "File Created",
        "last_action": "Last action performed: ",
        "help_title": "Help has arrived :)",
        "help_content": "The file entry box (Top Right of the GUI) is where you must specify your file path (if your current text file is in a different directory).\n\nWhatever file is typed in there (no need for file extensions!) will be what is either saved, loaded, or created (with that name in the local directory of this executable).\n\n\nIMPORTANT NOTE:\n\nUndo/redo is being improved and may occasionally have issues.",
        "select_file": "Select File",
        "save_as": "Save As",
        "clear_confirm": "Are you sure you want to clear all content?\nUnsaved changes will be lost!",
        "version_history_title": "Version History",
        "version_history_empty": "No version history available",
        "select_version": "Select version to restore:",
        "restore": "Restore",
        "file_type_filter": "Supported file types",
        "encoding_error": "Encoding Error",
        "encoding_error_msg": "File encoding not supported. Please ensure the file uses UTF-8 encoding.",
        "undo": "Undo",
        "redo": "Redo",
        "all_files": "All Files",
        "current_file": "Current File: ",
        "no_file": "None"
    }
}

# File type
currentFileType = "txt"  # Default txt file

# Visual variables (fonts)
MainFont = ("Arial", 9)
TextFont = ("Arial", 9)

# Misc variables
pyjotver = "PyJot v1.2"  # Current app version

# Global variables
BgColour = "#ededed"  # Default Light mode background
TextColour = "#36393e"  # Default Light mode text
currentFilename = ""  # Current opened file path


def get_text(key):
    """Get text based on current language"""
    return language[currentLanguage][key]


# App Closing functionality/handling
def ExitApp():
    """
    Prompts user if they want to exit the app via messagebox popup. Destroys interface on exit.
    """
    exitSentences = get_text("exit_messages")
    if messagebox.askokcancel(get_text("exit_messages")[2],
                               rand.choice(exitSentences) + "\n\n" + get_text("exit_confirm")):
        root.destroy()


def ToggleLanguage():
    """Toggle between Chinese and English"""
    global currentLanguage
    if currentLanguage == "zh":
        currentLanguage = "en"
    else:
        currentLanguage = "zh"
    RefreshUI()


def ToggleFileType():
    """Toggle between txt and md file types"""
    global currentFileType
    if currentFileType == "txt":
        currentFileType = "md"
    else:
        currentFileType = "txt"
    RefreshUI()


def ClearContent():
    """Clear all content including path and file info"""
    global undoStack, redoStack, currentFilename, currentFileType
    
    if messagebox.askokcancel(get_text("clear"), get_text("clear_confirm")):
        # Save current state for undo (including filename and file type)
        current_state = {
            "content": text_interface.get(1.0, "end-1c"),
            "filename": currentFilename,
            "filetype": currentFileType
        }
        undoStack.append(current_state)
        redoStack.clear()
        
        # Save to version history
        SaveToVersionHistory(current_state["content"])
        
        # Clear the text widget
        text_interface.delete("1.0", "end")
        
        # Clear filename entry
        filename_entry.delete(0, tk.END)
        filename_entry.insert(0, get_text("untitled_file"))
        
        # Reset current filename and file type
        currentFilename = ""
        currentFileType = "txt"
        
        # Update file type button
        filetype_button.config(text=f"{get_text('file_type')}: {get_text('txt_file')}")
        
        UpdateStatus(get_text("clear"))


def SaveToVersionHistory(content):
    """Save current content to version history"""
    global versionHistory
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    versionHistory.append({
        "timestamp": timestamp,
        "content": content
    })
    # Keep only last 10 versions
    if len(versionHistory) > 10:
        versionHistory = versionHistory[-10:]


def ShowVersionHistory():
    """Show version history dialog"""
    global text_interface
    
    if not versionHistory:
        messagebox.showinfo(get_text("version_history_title"), get_text("version_history_empty"))
        return
    
    # Create version history window
    history_window = tk.Toplevel(root)
    history_window.title(get_text("version_history_title"))
    history_window.geometry("400x300")
    history_window.configure(bg=BgColour)
    
    # Label
    label = tk.Label(history_window, text=get_text("select_version"), font=MainFont, bg=BgColour, fg=TextColour)
    label.pack(pady=10)
    
    # Listbox for versions
    listbox = tk.Listbox(history_window, font=MainFont, bg=BgColour, fg=TextColour)
    listbox.pack(fill="both", expand=True, padx=20, pady=10)
    
    # Populate listbox
    for i, version in enumerate(versionHistory):
        listbox.insert(tk.END, f"版本 {i+1}: {version['timestamp']}")
    
    # Restore button
    def RestoreVersion():
        selected = listbox.curselection()
        if selected:
            index = selected[0]
            version = versionHistory[index]
            
            # Save current state for undo
            current_state = {
                "content": text_interface.get(1.0, "end-1c"),
                "filename": currentFilename,
                "filetype": currentFileType
            }
            undoStack.append(current_state)
            redoStack.clear()
            
            # Restore selected version
            text_interface.delete("1.0", "end")
            text_interface.insert("1.0", version["content"])
            UpdateStatus(f"{get_text('restore')}: {version['timestamp']}")
            history_window.destroy()
    
    restore_button = tk.Button(history_window, text=get_text("restore"), font=MainFont, 
                               bg=BgColour, fg=TextColour, command=RestoreVersion)
    restore_button.pack(pady=10)


# Undo/Redo Functionality
def Undo():
    """
    Undo last action - supports undoing text changes, clears, etc.
    """
    global currentFilename, currentFileType
    
    if undoStack:
        try:
            # Save current state for redo
            current_state = {
                "content": text_interface.get(1.0, "end-1c"),
                "filename": currentFilename,
                "filetype": currentFileType
            }
            redoStack.append(current_state)
            
            # Get previous state
            prev_state = undoStack.pop()
            
            # Restore text content
            text_interface.delete("1.0", "end")
            text_interface.insert("1.0", prev_state["content"])
            
            # Restore filename if available
            if "filename" in prev_state:
                currentFilename = prev_state["filename"]
                filename_entry.delete(0, tk.END)
                if currentFilename:
                    filename_entry.insert(0, currentFilename)
                else:
                    filename_entry.insert(0, get_text("untitled_file"))
            
            # Restore file type if available
            if "filetype" in prev_state:
                currentFileType = prev_state["filetype"]
                filetype_text = get_text("txt_file") if currentFileType == "txt" else get_text("md_file")
                filetype_button.config(text=f"{get_text('file_type')}: {filetype_text}")
            
            print(f"\nUndo performed. Undo stack: {len(undoStack)}, Redo stack: {len(redoStack)}")
            UpdateStatus(get_text("undo"))
        except IndexError:
            messagebox.showerror(get_text("undo_failed"), get_text("undo_failed_msg"))
    else:
        messagebox.showerror(get_text("undo_failed"), get_text("undo_failed_msg"))


def Redo():
    """
    Redo last undone action.
    """
    global currentFilename, currentFileType
    
    if redoStack:
        try:
            # Save current state for undo
            current_state = {
                "content": text_interface.get(1.0, "end-1c"),
                "filename": currentFilename,
                "filetype": currentFileType
            }
            undoStack.append(current_state)
            
            # Get next state
            next_state = redoStack.pop()
            
            # Restore text content
            text_interface.delete("1.0", "end")
            text_interface.insert("1.0", next_state["content"])
            
            # Restore filename if available
            if "filename" in next_state:
                currentFilename = next_state["filename"]
                filename_entry.delete(0, tk.END)
                if currentFilename:
                    filename_entry.insert(0, currentFilename)
                else:
                    filename_entry.insert(0, get_text("untitled_file"))
            
            # Restore file type if available
            if "filetype" in next_state:
                currentFileType = next_state["filetype"]
                filetype_text = get_text("txt_file") if currentFileType == "txt" else get_text("md_file")
                filetype_button.config(text=f"{get_text('file_type')}: {filetype_text}")
            
            print(f"\nRedo performed. Undo stack: {len(undoStack)}, Redo stack: {len(redoStack)}")
            UpdateStatus(get_text("redo"))
        except IndexError:
            messagebox.showerror(get_text("redo_failed"), get_text("redo_failed_msg"))
    else:
        messagebox.showerror(get_text("redo_failed"), get_text("redo_failed_msg"))


def SaveModifiedText(textEntry):
    """
    Saves previously done action to undoStack to allow undo functionality.
    Now saves complete state including filename and file type.
    """
    global currentFilename, currentFileType
    
    # Create state object
    current_state = {
        "content": textEntry,
        "filename": currentFilename,
        "filetype": currentFileType
    }
    
    # Check if this is the same as the last state
    if undoStack and undoStack[-1]["content"] == textEntry:
        pass  # Do no modification to undoStack
    else:
        undoStack.append(current_state)
        # Clear redo stack when new action is performed
        redoStack.clear()


def SpellCheck(textEntry):
    """
    Simple spell check (placeholder for enchant library)
    """
    # Simple check - just show message for now
    messagebox.showinfo("Spell Check", "Spell check functionality is currently simplified.")


# File/App functionality
def UpdateStatus(action):
    """
    Record last action performed by user onscreen. Empty on startup.
    """
    Time = datetime.now()
    TimeOfAction = Time.strftime("%H:%M:%S")

    status = tk.Label(text=f"{get_text('last_action')}{action} @ {TimeOfAction}", 
                      font=MainFont, bg=BgColour, fg=TextColour)
    status.pack()
    # Adjusted position to prevent overlap
    status.place(y=45, x=110)


def GetFileExtension(filename):
    """Get file extension from filename, return empty string if no extension"""
    if '.' in filename:
        return filename.split('.')[-1].lower()
    return ""


def SaveFile(entry, raw_filename=""):
    """
    Saves text entry to a file using UTF-8 encoding.
    Uses file dialog if no filename provided.
    Does not force extension - allows user to specify full filename.
    """
    global currentFilename, currentFileType
    
    # Determine filename
    if not raw_filename or raw_filename == get_text("untitled_file"):
        # Use file dialog
        filetypes = [
            (get_text("txt_file"), "*.txt"),
            (get_text("md_file"), "*.md"),
            (get_text("all_files"), "*.*")
        ]
        
        filename = filedialog.asksaveasfilename(
            filetypes=filetypes,
            title=get_text("save_as")
        )
        
        if not filename:  # User cancelled
            return
    else:
        # Use provided filename as-is (don't force extension)
        filename = raw_filename
    
    try:
        # Save file with UTF-8 encoding
        with open(filename, "w", encoding="utf-8") as file:
            file.write(entry)
        
        currentFilename = filename
        
        # Determine file type from extension
        ext = GetFileExtension(filename)
        if ext == "md":
            currentFileType = "md"
        else:
            currentFileType = "txt"
        
        UpdateStatus(get_text("file_saved"))
        
        # Save to version history
        SaveToVersionHistory(entry)
        
        # Update filename entry
        filename_entry.delete(0, tk.END)
        filename_entry.insert(0, filename)
        
        # Update file type button
        filetype_text = get_text("txt_file") if currentFileType == "txt" else get_text("md_file")
        filetype_button.config(text=f"{get_text('file_type')}: {filetype_text}")
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file: {str(e)}")


def LoadFile():
    """
    Load a file using file dialog with UTF-8 encoding.
    """
    global currentFilename, currentFileType
    
    filetypes = [
        (get_text("file_type_filter"), "*.txt;*.md"),
        (get_text("txt_file"), "*.txt"),
        (get_text("md_file"), "*.md"),
        (get_text("all_files"), "*.*")
    ]
    
    filename = filedialog.askopenfilename(
        filetypes=filetypes,
        title=get_text("select_file")
    )
    
    if not filename:  # User cancelled
        return
    
    try:
        # Save current state for undo
        current_state = {
            "content": text_interface.get(1.0, "end-1c"),
            "filename": currentFilename,
            "filetype": currentFileType
        }
        if current_state["content"] or current_state["filename"]:
            undoStack.append(current_state)
            redoStack.clear()
            SaveToVersionHistory(current_state["content"])
        
        # Load file with UTF-8 encoding
        with open(filename, "r", encoding="utf-8") as file:
            fileContent = file.read()
        
        text_interface.delete("1.0", "end")
        text_interface.insert("1.0", fileContent)
        
        currentFilename = filename
        
        # Determine file type from extension
        ext = GetFileExtension(filename)
        if ext == "md":
            currentFileType = "md"
        else:
            currentFileType = "txt"
        
        UpdateStatus(get_text("file_loaded"))
        
        # Update filename entry
        filename_entry.delete(0, tk.END)
        filename_entry.insert(0, filename)
        
        # Update file type button
        filetype_text = get_text("txt_file") if currentFileType == "txt" else get_text("md_file")
        filetype_button.config(text=f"{get_text('file_type')}: {filetype_text}")
            
    except FileNotFoundError:
        UpdateStatus(get_text("file_not_found"))
        messagebox.showerror(get_text("file_not_found"), get_text("file_not_found_msg"))
    except UnicodeDecodeError:
        messagebox.showerror(get_text("encoding_error"), get_text("encoding_error_msg"))


def NewFile(raw_filename=""):
    """
    Create a new empty file.
    Does not force extension - allows user to specify full filename.
    """
    global currentFilename, currentFileType, undoStack, redoStack
    
    # Save current state for undo if there's content or filename
    current_state = {
        "content": text_interface.get(1.0, "end-1c"),
        "filename": currentFilename,
        "filetype": currentFileType
    }
    if current_state["content"] or current_state["filename"]:
        undoStack.append(current_state)
        redoStack.clear()
        SaveToVersionHistory(current_state["content"])
    
    # Determine filename
    if not raw_filename or raw_filename == get_text("untitled_file"):
        # Use file dialog
        filetypes = [
            (get_text("txt_file"), "*.txt"),
            (get_text("md_file"), "*.md"),
            (get_text("all_files"), "*.*")
        ]
        
        filename = filedialog.asksaveasfilename(
            filetypes=filetypes,
            title=get_text("new_file")
        )
        
        if not filename:  # User cancelled
            return
    else:
        # Use provided filename as-is (don't force extension)
        filename = raw_filename
    
    try:
        # Create empty file
        with open(filename, "w", encoding="utf-8") as f:
            pass
        
        currentFilename = filename
        
        # Determine file type from extension
        ext = GetFileExtension(filename)
        if ext == "md":
            currentFileType = "md"
        else:
            currentFileType = "txt"
        
        UpdateStatus(get_text("file_created"))
        
        # Clear text widget
        text_interface.delete("1.0", "end")
        
        # Update filename entry
        filename_entry.delete(0, tk.END)
        filename_entry.insert(0, filename)
        
        # Update file type button
        filetype_text = get_text("txt_file") if currentFileType == "txt" else get_text("md_file")
        filetype_button.config(text=f"{get_text('file_type')}: {filetype_text}")
        
    except Exception as e:
        messagebox.showerror("Error", f"Failed to create file: {str(e)}")


# Main UI Handling/Creation Stuff
def CreateMainUI():
    """
    Creates and places all onscreen widgets on root startup.
    """
    global text_interface, filename_entry, saveFile_button, loadFile_button, newFile_button
    global help_button, clear_button, version_button, language_button, filetype_button
    global exit_button, SystemDate, undo_button, redo_button

    print("Root created.")  # Debug message

    # Handling events in window
    root.protocol("WM_DELETE_WINDOW", lambda: ExitApp())
    
    # Set background
    root.configure(bg=BgColour)
    
    # Misc/Pretty things
    SystemDate = tk.Label(root, text=datetime.today().strftime("%Y-%m-%d"), 
                          font=MainFont, bg=BgColour, fg=TextColour)
    
    # Creating text entries
    text_interface = tk.Text(root, wrap="word")  # Wrap allows word wrapping inside Text widget

    # Binding undo/redo events for later use
    text_interface.bind("<Control-z>", 
                       lambda event: Undo())
    text_interface.bind("<Control-y>", 
                       lambda event: Redo())
    text_interface.bind("<<Modified>>", 
                       lambda event: SaveModifiedText(text_interface.get(1.0, "end-1c")))

    filename_entry = tk.Entry(root)

    # Creating buttons
    # Top row buttons (save, load, new)
    saveFile_button = tk.Button(root, text=get_text("save_file"), font=MainFont, 
                                bg=BgColour, fg=TextColour,
                                command=lambda: SaveFile(text_interface.get(1.0, "end-1c"), filename_entry.get()))
    
    loadFile_button = tk.Button(root, text=get_text("load_file"), font=MainFont, 
                                bg=BgColour, fg=TextColour,
                                command=LoadFile)
    
    newFile_button = tk.Button(root, text=get_text("new_file"), font=MainFont, 
                               bg=BgColour, fg=TextColour,
                               command=lambda: NewFile(filename_entry.get()))
    
    # Second row buttons (undo, redo, clear)
    undo_button = tk.Button(root, text=get_text("undo"), font=MainFont, 
                            bg=BgColour, fg=TextColour,
                            command=Undo)
    
    redo_button = tk.Button(root, text=get_text("redo"), font=MainFont, 
                            bg=BgColour, fg=TextColour,
                            command=Redo)
    
    clear_button = tk.Button(root, text=get_text("clear"), font=MainFont, 
                             bg=BgColour, fg=TextColour,
                             command=ClearContent)
    
    # Third row buttons (version, language, file type)
    version_button = tk.Button(root, text=get_text("version_history"), font=MainFont, 
                               bg=BgColour, fg=TextColour,
                               command=ShowVersionHistory)
    
    language_button = tk.Button(root, text=f"{get_text('language')}: {get_text('chinese') if currentLanguage == 'zh' else get_text('english')}", 
                                font=MainFont, bg=BgColour, fg=TextColour,
                                command=ToggleLanguage)
    
    filetype_button = tk.Button(root, text=f"{get_text('file_type')}: {get_text('txt_file') if currentFileType == 'txt' else get_text('md_file')}", 
                                font=MainFont, bg=BgColour, fg=TextColour,
                                command=ToggleFileType)
    
    # Fourth row buttons (help, exit)
    help_button = tk.Button(root, text=get_text("help"), font=MainFont, 
                            bg=BgColour, fg=TextColour,
                            command=lambda: messagebox.showinfo(get_text("help_title"), get_text("help_content")))
    
    exit_button = tk.Button(root, background="#d66363", text=get_text("exit"), 
                           font=MainFont, command=ExitApp)
    
    # Packing Area - Adjusted to prevent overlap
    text_interface.pack(fill="both", expand=True, padx=(120, 20), pady=(80, 30))
    text_interface.insert(1.0, f"{pyjotver}: {get_text('get_started')}")
    text_interface.configure(font=TextFont, bg=BgColour, fg=TextColour)

    filename_entry.pack()
    filename_entry.insert(0, get_text("untitled_file"))
    filename_entry.configure(font=TextFont, bg=BgColour, fg=TextColour)

    SystemDate.pack()
    
    # Place buttons - Rearranged to prevent overlap
    # Top row (y=10)
    saveFile_button.place(x=10, y=10, width=80)
    loadFile_button.place(x=100, y=10, width=80)
    newFile_button.place(x=190, y=10, width=80)
    
    # Second row (y=45)
    undo_button.place(x=10, y=45, width=80)
    redo_button.place(x=100, y=45, width=80)
    clear_button.place(x=190, y=45, width=80)
    
    # Third row (y=80)
    version_button.place(x=10, y=80, width=80)
    language_button.place(x=100, y=80, width=80)
    filetype_button.place(x=190, y=80, width=80)
    
    # Fourth row (y=115)
    help_button.place(x=10, y=115, width=80)
    exit_button.place(x=100, y=115, width=80)
    
    # Filename entry - moved to top right with more space
    filename_entry.place(x=400, y=10, width=280, height=30)
    
    # Date at bottom left
    SystemDate.place(x=10, y=470)
    
    # Update status
    UpdateStatus("App Started")


def RefreshUI():
    """Refresh UI after language or file type change"""
    global saveFile_button, loadFile_button, newFile_button, clear_button
    global version_button, language_button, filetype_button, help_button
    global exit_button, SystemDate, text_interface, filename_entry
    global undo_button, redo_button
    
    # Update window title
    root.title(get_text("app_title"))
    
    # Update buttons
    saveFile_button.config(text=get_text("save_file"))
    loadFile_button.config(text=get_text("load_file"))
    newFile_button.config(text=get_text("new_file"))
    undo_button.config(text=get_text("undo"))
    redo_button.config(text=get_text("redo"))
    clear_button.config(text=get_text("clear"))
    version_button.config(text=get_text("version_history"))
    language_button.config(text=f"{get_text('language')}: {get_text('chinese') if currentLanguage == 'zh' else get_text('english')}")
    filetype_button.config(text=f"{get_text('file_type')}: {get_text('txt_file') if currentFileType == 'txt' else get_text('md_file')}")
    help_button.config(text=get_text("help"))
    exit_button.config(text=get_text("exit"))
    
    # Update date
    SystemDate.config(text=datetime.today().strftime("%Y-%m-%d"))
    
    # Update status
    UpdateStatus("UI Refreshed")


# Function Calls
CreateMainUI()

# Handle user interaction in event loop while root is open
root.mainloop()
