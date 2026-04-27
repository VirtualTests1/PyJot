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
root.geometry("800x600")  # Increased window size for better layout
root.minsize(700, 500)  # Set minimum window size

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
        "help_content": "文件输入框（GUI 顶部右侧）用于指定文件路径（如果您的文本文件不在当前目录）。\n\n输入框中的文件名（无需扩展名）将用于保存、打开或创建文件（在当前目录中创建）。\n\n\n快捷键：\n- Ctrl+Z：撤销\n- Ctrl+Y：重做",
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
        "no_file": "无",
        "file_name_label": "文件名：",
        "status_label": "状态："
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
        "last_action": "Last action: ",
        "help_title": "Help has arrived :)",
        "help_content": "The file entry box (Top Right of the GUI) is where you must specify your file path (if your current text file is in a different directory).\n\nWhatever file is typed in there (no need for file extensions!) will be what is either saved, loaded, or created (with that name in the local directory of this executable).\n\n\nShortcuts:\n- Ctrl+Z: Undo\n- Ctrl+Y: Redo",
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
        "no_file": "None",
        "file_name_label": "File Name: ",
        "status_label": "Status: "
    }
}

# File type
currentFileType = "txt"  # Default txt file

# Visual variables (fonts)
MainFont = ("Arial", 9)
TextFont = ("Arial", 10)
ButtonFont = ("Arial", 9)

# Misc variables
pyjotver = "PyJot v1.3"  # Current app version

# Global variables
BgColour = "#f5f5f5"  # Light gray background
TextColour = "#333333"  # Dark text
ButtonBg = "#e0e0e0"  # Button background
ButtonFg = "#333333"  # Button text
HighlightBg = "#4a90d9"  # Highlight color for important buttons
HighlightFg = "#ffffff"  # Highlight text color
currentFilename = ""  # Current opened file path

# UI Components (will be created later)
status_label = None
filename_entry = None
text_interface = None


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
    history_window.geometry("450x350")
    history_window.configure(bg=BgColour)
    history_window.transient(root)  # Set to be on top of main window
    history_window.grab_set()  # Make it modal
    
    # Label
    label = tk.Label(history_window, text=get_text("select_version"), font=MainFont, bg=BgColour, fg=TextColour)
    label.pack(pady=10)
    
    # Listbox for versions
    listbox = tk.Listbox(history_window, font=MainFont, bg="#ffffff", fg=TextColour, 
                         selectbackground=HighlightBg, selectforeground=HighlightFg,
                         height=10)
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
    
    # Button frame
    button_frame = tk.Frame(history_window, bg=BgColour)
    button_frame.pack(pady=10)
    
    restore_button = tk.Button(button_frame, text=get_text("restore"), font=ButtonFont, 
                               bg=HighlightBg, fg=HighlightFg, command=RestoreVersion,
                               padx=20, pady=5)
    restore_button.pack(side=tk.LEFT, padx=5)
    
    cancel_button = tk.Button(button_frame, text=get_text("exit"), font=ButtonFont, 
                              bg=ButtonBg, fg=ButtonFg, command=history_window.destroy,
                              padx=20, pady=5)
    cancel_button.pack(side=tk.LEFT, padx=5)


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
    Update status label with last action performed.
    """
    global status_label
    Time = datetime.now()
    TimeOfAction = Time.strftime("%H:%M:%S")
    
    status_text = f"{get_text('last_action')}{action} @ {TimeOfAction}"
    if status_label:
        status_label.config(text=status_text)
    else:
        # Create status label if it doesn't exist
        status_label = tk.Label(text=status_text, font=MainFont, bg=BgColour, fg=TextColour)
        status_label.pack()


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
    Uses a clean, organized layout with frames to prevent overlap.
    """
    global text_interface, filename_entry, saveFile_button, loadFile_button, newFile_button
    global help_button, clear_button, version_button, language_button, filetype_button
    global exit_button, undo_button, redo_button, status_label

    print("Root created.")  # Debug message

    # Handling events in window
    root.protocol("WM_DELETE_WINDOW", lambda: ExitApp())
    
    # Set background
    root.configure(bg=BgColour)
    
    # Configure grid weights for resizing
    root.grid_rowconfigure(1, weight=1)  # Text area row should expand
    root.grid_columnconfigure(1, weight=1)  # Text area column should expand
    
    # === Top Frame (for title, filename, and status) ===
    top_frame = tk.Frame(root, bg=BgColour, padx=10, pady=10)
    top_frame.grid(row=0, column=0, columnspan=2, sticky="ew")
    
    # Title
    title_label = tk.Label(top_frame, text=pyjotver, font=("Arial", 14, "bold"), 
                           bg=BgColour, fg=HighlightBg)
    title_label.pack(side=tk.LEFT, padx=10)
    
    # Filename label and entry
    filename_label = tk.Label(top_frame, text=get_text("file_name_label"), font=MainFont, 
                              bg=BgColour, fg=TextColour)
    filename_label.pack(side=tk.LEFT, padx=(20, 5))
    
    global filename_entry
    filename_entry = tk.Entry(top_frame, font=TextFont, bg="#ffffff", fg=TextColour, 
                              relief=tk.SOLID, borderwidth=1)
    filename_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5)
    filename_entry.insert(0, get_text("untitled_file"))
    
    # === Left Frame (for buttons) ===
    left_frame = tk.Frame(root, bg=BgColour, padx=10, pady=10)
    left_frame.grid(row=1, column=0, sticky="ns")
    
    # Button styling
    button_style = {
        "font": ButtonFont,
        "bg": ButtonBg,
        "fg": ButtonFg,
        "relief": tk.RAISED,
        "borderwidth": 1,
        "padx": 10,
        "pady": 5,
        "width": 12
    }
    
    highlight_style = {
        "font": ButtonFont,
        "bg": HighlightBg,
        "fg": HighlightFg,
        "relief": tk.RAISED,
        "borderwidth": 1,
        "padx": 10,
        "pady": 5,
        "width": 12
    }
    
    danger_style = {
        "font": ButtonFont,
        "bg": "#d9534f",
        "fg": "#ffffff",
        "relief": tk.RAISED,
        "borderwidth": 1,
        "padx": 10,
        "pady": 5,
        "width": 12
    }
    
    # File operations buttons (highlighted)
    file_frame = tk.LabelFrame(left_frame, text="文件操作", font=ButtonFont, 
                                bg=BgColour, fg=TextColour, padx=5, pady=5)
    file_frame.pack(fill=tk.X, pady=5)
    
    saveFile_button = tk.Button(file_frame, text=get_text("save_file"), **highlight_style,
                                command=lambda: SaveFile(text_interface.get(1.0, "end-1c"), filename_entry.get()))
    saveFile_button.pack(fill=tk.X, pady=2)
    
    loadFile_button = tk.Button(file_frame, text=get_text("load_file"), **highlight_style,
                                command=LoadFile)
    loadFile_button.pack(fill=tk.X, pady=2)
    
    newFile_button = tk.Button(file_frame, text=get_text("new_file"), **highlight_style,
                               command=lambda: NewFile(filename_entry.get()))
    newFile_button.pack(fill=tk.X, pady=2)
    
    # Edit operations buttons
    edit_frame = tk.LabelFrame(left_frame, text="编辑操作", font=ButtonFont, 
                               bg=BgColour, fg=TextColour, padx=5, pady=5)
    edit_frame.pack(fill=tk.X, pady=5)
    
    undo_button = tk.Button(edit_frame, text=get_text("undo"), **button_style,
                            command=Undo)
    undo_button.pack(fill=tk.X, pady=2)
    
    redo_button = tk.Button(edit_frame, text=get_text("redo"), **button_style,
                            command=Redo)
    redo_button.pack(fill=tk.X, pady=2)
    
    clear_button = tk.Button(edit_frame, text=get_text("clear"), **danger_style,
                             command=ClearContent)
    clear_button.pack(fill=tk.X, pady=2)
    
    # Settings buttons
    settings_frame = tk.LabelFrame(left_frame, text="设置", font=ButtonFont, 
                                    bg=BgColour, fg=TextColour, padx=5, pady=5)
    settings_frame.pack(fill=tk.X, pady=5)
    
    version_button = tk.Button(settings_frame, text=get_text("version_history"), **button_style,
                               command=ShowVersionHistory)
    version_button.pack(fill=tk.X, pady=2)
    
    language_button = tk.Button(settings_frame, text=f"{get_text('language')}: {get_text('chinese') if currentLanguage == 'zh' else get_text('english')}", 
                                **button_style,
                                command=ToggleLanguage)
    language_button.pack(fill=tk.X, pady=2)
    
    filetype_button = tk.Button(settings_frame, text=f"{get_text('file_type')}: {get_text('txt_file') if currentFileType == 'txt' else get_text('md_file')}", 
                                **button_style,
                                command=ToggleFileType)
    filetype_button.pack(fill=tk.X, pady=2)
    
    # Help and Exit buttons
    help_exit_frame = tk.Frame(left_frame, bg=BgColour)
    help_exit_frame.pack(fill=tk.X, pady=10)
    
    help_button = tk.Button(help_exit_frame, text=get_text("help"), **button_style,
                            command=lambda: messagebox.showinfo(get_text("help_title"), get_text("help_content")))
    help_button.pack(fill=tk.X, pady=2)
    
    exit_button = tk.Button(help_exit_frame, text=get_text("exit"), **danger_style,
                           command=ExitApp)
    exit_button.pack(fill=tk.X, pady=2)
    
    # === Center Frame (for text area) ===
    center_frame = tk.Frame(root, bg=BgColour, padx=10, pady=10)
    center_frame.grid(row=1, column=1, sticky="nsew")
    
    # Configure grid for center frame
    center_frame.grid_rowconfigure(0, weight=1)
    center_frame.grid_columnconfigure(0, weight=1)
    
    # Create text widget with scrollbar
    text_frame = tk.Frame(center_frame, bg=BgColour)
    text_frame.grid(row=0, column=0, sticky="nsew")
    
    # Scrollbar
    scrollbar = tk.Scrollbar(text_frame)
    scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    text_interface = tk.Text(text_frame, wrap=tk.WORD, font=TextFont, 
                              bg="#ffffff", fg=TextColour, 
                              insertbackground=TextColour,
                              selectbackground=HighlightBg,
                              selectforeground=HighlightFg,
                              yscrollcommand=scrollbar.set,
                              relief=tk.SOLID, borderwidth=1)
    text_interface.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
    
    scrollbar.config(command=text_interface.yview)
    
    # Insert welcome text
    text_interface.insert(tk.END, f"{pyjotver}: {get_text('get_started')}\n")
    
    # Binding undo/redo events for later use
    text_interface.bind("<Control-z>", 
                       lambda event: Undo())
    text_interface.bind("<Control-y>", 
                       lambda event: Redo())
    text_interface.bind("<<Modified>>", 
                       lambda event: SaveModifiedText(text_interface.get(1.0, "end-1c")))
    
    # === Bottom Frame (for status bar) ===
    bottom_frame = tk.Frame(root, bg="#e0e0e0", padx=10, pady=5)
    bottom_frame.grid(row=2, column=0, columnspan=2, sticky="ew")
    
    # Status label
    status_label = tk.Label(bottom_frame, text="", font=MainFont, 
                            bg="#e0e0e0", fg=TextColour, anchor=tk.W)
    status_label.pack(side=tk.LEFT, fill=tk.X, expand=True)
    
    # Date label
    date_label = tk.Label(bottom_frame, text=datetime.today().strftime("%Y-%m-%d"), 
                          font=MainFont, bg="#e0e0e0", fg=TextColour)
    date_label.pack(side=tk.RIGHT)
    
    # Update status
    UpdateStatus("App Started")


def RefreshUI():
    """Refresh UI after language or file type change"""
    global saveFile_button, loadFile_button, newFile_button, clear_button
    global version_button, language_button, filetype_button, help_button
    global exit_button, text_interface, filename_entry
    global undo_button, redo_button, status_label
    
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
    
    # Update filename entry if it's the default
    if filename_entry.get() == language["zh"]["untitled_file"] or \
       filename_entry.get() == language["en"]["untitled_file"]:
        filename_entry.delete(0, tk.END)
        filename_entry.insert(0, get_text("untitled_file"))
    
    # Update status
    UpdateStatus("UI Refreshed")


# Function Calls
CreateMainUI()

# Handle user interaction in event loop while root is open
root.mainloop()
