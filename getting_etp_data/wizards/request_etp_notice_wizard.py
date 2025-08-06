from datetime import datetime, timedelta
import string
import json
import random

from odoo import api, models, fields


class RequestEtpNoticeWizard(models.TransientModel):
    _name = "request.etp.notice.wizard"
    _description = "Request data Wizard"

    date_from = fields.Date(
        string="Date From"
    )
    inn = fields.Char(
        string="INN",
    )

    def make_request(self):
        """
            Returns json data
        """
        # requests.get() Here, a test data structure is created, instead of a real API request.
        test_json = self.generate_test_data_json(self.inn, fields.Date.to_string(self.date_from))
        json_list = json.loads(test_json)
        for notice in json_list:
            print(f"Notice - {notice}")
            notice_id = self.env["etp.notice"].create({
                "name": notice.get("name", ""),
                "submission_date": notice.get("submission_date"),
                "inn": notice.get("state"),
                "state": notice.get("state", "draft"),
            })
            for lot in notice.get("lot_ids", []):
                # protocols = "".join(lot.get("protocols", []))

                protocols_result = ""
                for p in lot.get("protocols", []):
                    for d, v in p.items():
                        protocols_result += f"{d}: {v}\n"

                self.env["notice.lot"].create({
                    "notice_id": notice_id.id,
                    "number": lot.get("lot_number", ""),
                    "name": lot.get("lot_name", ""),
                    "state": lot.get("lot_status", "draft"),
                    "failed_reason": lot.get("failed_reason", ""),
                    "participant_information": lot.get("participant_information", ""),
                    "winner_1": lot.get("winner", ""),
                    "winner_2": lot.get("second_place", ""),
                    "protocols": lot.get("protocols", ""),
                    # "attachment_ids": lot.get("documents", ""),  # commented for test only
                    "documents_test_field": protocols_result or "",  # Field for test only
                })
        return True

    @api.model
    def generate_test_data_json(self, inn, date_from_str):
        date_from = datetime.strptime(date_from_str, "%Y-%m-%d")

        def random_string(length=6):
            return "".join(random.choices(string.ascii_uppercase + string.digits, k=length))

        def random_date(start, end):
            delta = end - start
            random_days = random.randint(0, delta.days)
            return start + timedelta(days=random_days)

        def generate_participant():
            return {
                "name": random.choice(["Иван Иванов", "ООО Ромашка", "Петр Петров", "ЗАО Лотус"]),
                "inn": "".join(random.choices(string.digits, k=10)),
                "price": round(random.uniform(10000, 100000), 2)
            }

        def generate_protocol():
            return {
                "date_time": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                "files": ["https://example.com/file1.pdf", "https://example.com/file2.pdf"],
                "name": "Протокол №" + random_string(4),
                "status": random.choice(["Подтвержден", "В ожидании"])
            }

        def generate_lot():
            lot_status = random.choice(
                ["draft", "finished", "failed", "done", "canceled", "other"]
            )
            lot = {
                "lot_number": random_string(5),
                "lot_name": "Лот " + random_string(3),
                "lot_status": lot_status,
            }

            # if notice_status == "finished":
            if lot_status == "failed":
                lot.update({
                    "failed_reason": random.choice(["Отсутствие заявок", "Низкая цена"]),
                    "participant_information": generate_participant() if random.choice([True, False]) else None
                })
            elif lot_status == "done":
                lot.update({
                    "winner": generate_participant(),
                    "second_place": generate_participant(),
                    "protocols": [generate_protocol() for _ in range(random.randint(1,1))],
                    "documents": [
                        {"name": "Документ о победе " + random_string(3), "file": "https://example.com/doc.pdf"} for _
                        in range(random.randint(1, 2))
                    ]
                })
            elif notice_status == "canceled":
                lot.update({
                    "documents": [{"name": "Документ об отмене " + random_string(3), "file": "https://example.com/doc.pdf"} for _ in range(random.randint(1,2))]
                })
            else:
                pass

            return lot

        notices = []
        notice_states = ["draft", "done", "failed", "other"]
        num_notices = random.randint(1, 5)

        for _ in range(num_notices):
            notice_status = random.choice(notice_states)
            notice_date = random_date(date_from, datetime.now())
            notice = {
                "name": "ИЗВ-" + random_string(6),
                "submission_date": notice_date.strftime("%Y-%m-%d"),
                "inn": inn,
                "state": notice_status,
                "lot_ids": []
            }
            for _ in range(random.randint(1, 5)):
                notice["lot_ids"].append(generate_lot())

            notices.append(notice)

        return json.dumps(notices, ensure_ascii=False, indent=2)
