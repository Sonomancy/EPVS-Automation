import os
import datetime
from workdrive_client import WorkDriveClient
from cliq_client import CliqClient
import config

class EPVSAutomation:
    def __init__(self):
        self.wd_client = WorkDriveClient()
        self.cliq_client = CliqClient()
        self.folder_id = config.TARGET_FOLDER_ID

    def run(self):
        print("Starting EPVS Automation...")
        try:
            # 1. Notify Start
            self.cliq_client.send_message("🤖 **EPVS Automation Bot Started**\nProcessing has begun...")

            # 2. Process Data (Placeholder)
            timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
            report_filename = f"report_{timestamp}.txt"
            
            print(f"Generating report: {report_filename}")
            with open(report_filename, "w") as f:
                f.write(f"EPVS Automation Report\nGenerated at: {datetime.datetime.now()}\n")
                f.write("Status: Success\n")
                f.write("Details: This is a placeholder report for the automation framework.\n")

            # 3. Upload to WorkDrive
            print("Uploading report to WorkDrive...")
            if self.folder_id:
                upload_result = self.wd_client.upload_file(report_filename, self.folder_id)
                if upload_result:
                    print("Upload successful.")
                else:
                    raise Exception("Failed to upload report to WorkDrive.")
            else:
                raise Exception("Target Folder ID not configured.")

            # 4. Notify End
            self.cliq_client.send_message(f"✅ **Job Completed Successfully**\nReport uploaded: `{report_filename}`")
            print("Job completed.")

        except Exception as e:
            error_msg = f"❌ **Job Failed**\nError: {str(e)}"
            print(error_msg)
            self.cliq_client.send_message(error_msg)
        
        finally:
            # Cleanup local file
            if 'report_filename' in locals() and os.path.exists(report_filename):
                os.remove(report_filename)
                print("Local report file cleaned up.")

if __name__ == "__main__":
    bot = EPVSAutomation()
    bot.run()
