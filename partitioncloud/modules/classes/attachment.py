import os

from ..db import get_db


class Attachment():
    def __init__(self, uuid=None, data=None):
        db = get_db()
        if uuid is not None:
            self.uuid = uuid
            data = db.execute(
                """
                SELECT * FROM attachments
                WHERE uuid = ?
                """,
                (self.uuid,)
            ).fetchone()
            if data is None:
                raise LookupError

        elif data is not None:
            self.uuid = data["uuid"]

        else:
            raise LookupError

        self.name = data["name"]
        self.user_id = data["user_id"]
        self.filetype = data["filetype"]
        self.partition_uuid = data["partition_uuid"]
        self.is_view = data["is_view"]
        self.has_mpos = data["has_mpos"]

    def delete(self, instance_path) -> None:
        db = get_db()
        db.execute(
            """
            DELETE FROM attachments
            WHERE uuid = ?
            """,
            (self.uuid,)
        )
        db.commit()

        paths = [f"{instance_path}/attachments/{self.uuid}.{self.filetype}"]
        if self.has_mpos:
            paths.append(f"{instance_path}/attachments/{self.uuid}.mpos")

        for path in paths:
            if os.path.exists(path):
                os.remove(path)

    def __repr__(self):
        return f"<Attachment {self.name}.{self.filetype}>"
