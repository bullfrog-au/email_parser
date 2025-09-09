import gui_app

if __name__ == "__main__":
    app = gui_app.GUI_Application()


    data = {
        "date": "2023-10-01",
        "platform": "Web",
        "oim": "OIM123",
        "today": [
            {
                "method": "Method 1",
                "location": "Location 1",
                "mwo": "MWO 1",
                "technicians": "Tech 1",
                "completion": "100%",
                "equipment": "Equip 1"
            }
        ],
        "delays": "Delay details here",
        "other": "Other details here",
        "tomorrow": [
            {
                "plan": "Plan A",
                "mwo": "MWO A",
                "technicians": "Tech A"
            }
        ],
        "access_requirements": "Access requirements details here",
        "equipment": [
            {
                "equipment": "Equipment 1",
                "serial_number": "SN123",
                "cal_due": "2023-10-15",
                "tag_due": "2023-10-20",
                "issues": "No issues"
            },
            {
                "equipment": "Equipment 2",
                "serial_number": "SN124",
                "cal_due": "2023-10-16",
                "tag_due": "2023-10-21",
                "issues": "No issues"
            }
        ],
        "gangbox_inventory": "Gangbox inventory details here",
        "missing_damaged": "Missing or damaged items details here",
        "items_required": "Items required details here"
    }

    app.run(data)
