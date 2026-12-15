"""Projeto backend da Intranet PortalBrasil: o site de desenvolvimento."""

import logging

from zope.i18nmessageid import MessageFactory

__version__ = "1.0.0"

PACKAGE_NAME = "project"

_ = MessageFactory(PACKAGE_NAME)

logger = logging.getLogger(PACKAGE_NAME)
