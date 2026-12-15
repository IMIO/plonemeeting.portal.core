# -*- coding: utf-8 -*-
from imio.secretfield.migration import convert_attribute
from plonemeeting.portal.core.migrations import PlonemeetingMigrator

import logging


logger = logging.getLogger("plonemeeting.portal.core")


class MigrateTo2700(PlonemeetingMigrator):
    def _convert_institution_passwords(self):
        """Turn the password of each institution into a Secret.

        The password field of the institution is a secret field. An empty
        password becomes no secret.
        """
        brains = self.catalog(portal_type="Institution")
        converted = 0
        for brain in brains:
            if convert_attribute(brain.getObject(), "password"):
                converted += 1
        logger.info("Converted the password of %d institutions out of %d", converted, len(brains))

    def run(self):
        logger.info("Migrating to plonemeeting.portal.core 2700")
        self._convert_institution_passwords()
        logger.info("Migration to plonemeeting.portal.core 2700 done.")


def migrate(context):
    """Turn the password of each institution into a Secret."""
    migrator = MigrateTo2700(context)
    migrator.run()
    migrator.finish()
