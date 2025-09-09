import win32com.client as client
import os, shutil, time

#Open a .msg file save to dir
def open_email_file(file_path):
    outlook = client.Dispatch("Outlook.Application").GetNamespace("MAPI")
    msg = outlook.OpenSharedItem(file_path)
    return msg

def close_email_file(msg):
    msg.Close(False)

def save_email_attachments(msg, save_dir):
    create_dir_if_not_exists(save_dir)
    files = []
    attachments = msg.Attachments
    for i in range(1, attachments.Count + 1):
        attachment = attachments.Item(i)
        if attachment.FileName and attachment.FileName.endswith(('.doc', '.docx')):
            attachment.SaveAsFile(f"{save_dir}\\{attachment.FileName}")
            files.append(attachment.FileName)
    return files

def create_dir_if_not_exists(dir_path):
    if not os.path.exists(dir_path):
        os.makedirs(dir_path)

def get_msg_properties(msg):
    properties = {
        "Subject": msg.Subject,
        "Sender": msg.SenderName,
        "To": msg.To,
        "CC": msg.CC
    }
    return properties

def move_file(src, dest):
    create_dir_if_not_exists(dest)
    if os.path.exists(dest):
        base, extension = os.path.splitext(os.path.basename(src))
        counter = 1
        new_dest = os.path.join(dest, f"{base}_{counter}{extension}")
        while os.path.exists(new_dest):
            counter += 1
            new_dest = os.path.join(dest, f"{base}_{counter}{extension}")
        dest = new_dest
    shutil.move(src, dest)

msg_dir = r"C:\Users\Tom\Desktop\Esso Projects\Daily Summary\email_samples"
save_dir = r"C:\Users\Tom\Desktop\Esso Projects\Daily Summary\email_samples\attachments"
processed = []
for filename in os.listdir(msg_dir):
    if filename.endswith('.msg'):
        msg_path = os.path.join(msg_dir, filename)
        msg = open_email_file(msg_path)
        print(f"Processing file: {filename}")
        print(get_msg_properties(msg))
        print('Files:')
        files = save_email_attachments(msg, save_dir)
        close_email_file(msg)
        for file in files:
            print(f" - {file}")
        print("\n")
        
        if len(files) > 0:
            processed.append(os.path.join(msg_dir, filename))

for file in processed:
    move_file(file, os.path.join(msg_dir, "processed", os.path.basename(file)))
