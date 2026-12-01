# Copyright 2026 IT Brasil
# License LGPL-3.0 or later (https://www.gnu.org/licenses/lgpl).

from odoo.tests import TransactionCase, tagged


@tagged("post_install", "-at_install")
class TestSubtaskPipeline(TransactionCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.Task = cls.env["project.task"]
        cls.project = cls.env["project.project"].create({"name": "Pipeline"})
        cls.other_project = cls.env["project.project"].create({"name": "Other"})
        cls.parent = cls.Task.create({"name": "Parent", "project_id": cls.project.id})

    def _subtask(self, name="Child"):
        return self.Task.create(
            {"name": name, "parent_id": self.parent.id, "project_id": self.project.id}
        )

    def test_default_keeps_odoo_behaviour(self):
        child = self._subtask()
        self.assertFalse(child.display_in_project)

    def test_flag_shows_existing_subtasks(self):
        child = self._subtask()
        self.project.show_subtasks_in_pipeline = True
        self.assertTrue(child.display_in_project)

    def test_flag_shows_new_subtasks(self):
        self.project.show_subtasks_in_pipeline = True
        child = self._subtask()
        self.assertTrue(child.display_in_project)

    def test_new_subtask_created_from_parent_list(self):
        self.project.show_subtasks_in_pipeline = True
        self.parent.write({"child_ids": [(0, 0, {"name": "From list"})]})
        self.assertTrue(self.parent.child_ids.display_in_project)

    def test_setting_parent_on_existing_task(self):
        self.project.show_subtasks_in_pipeline = True
        task = self.Task.create({"name": "Loose", "project_id": self.project.id})
        task.parent_id = self.parent
        self.assertTrue(task.display_in_project)

    def test_unflag_hides_subtasks_again(self):
        child = self._subtask()
        self.project.show_subtasks_in_pipeline = True
        self.project.show_subtasks_in_pipeline = False
        self.assertFalse(child.display_in_project)

    def test_other_project_not_affected(self):
        self.project.show_subtasks_in_pipeline = True
        other_parent = self.Task.create(
            {"name": "Other parent", "project_id": self.other_project.id}
        )
        child = self.Task.create(
            {
                "name": "Other child",
                "parent_id": other_parent.id,
                "project_id": self.other_project.id,
            }
        )
        self.assertFalse(child.display_in_project)

    def test_archive_parent_archives_shown_subtasks(self):
        child = self._subtask()
        self.project.show_subtasks_in_pipeline = True
        self.parent.action_archive()
        self.assertFalse(child.active)
