from datetime import datetime
from enum import StrEnum
from types import SimpleNamespace
from typing import NamedTuple


class ExtractType(StrEnum):
    FULL = 'full_directdata'
    INCREMENTAL = 'increamental_directdata'
    LOG = 'log_directdata'


class ComponentType(StrEnum):
    DOCUMENT = 'document'
    OBJECT = 'object'
    PICKLIST = 'picklist'
    WORKFLOW = 'workflow'
    LOG = 'log'


class ManifestType(StrEnum):
    UPDATES = 'updates'
    DELETES = 'deletes'


class ColumnType(StrEnum):
    STRING = 'string'
    LONGTEXT = 'longtext'
    NUMBER = 'number'
    DATE = 'date'
    DATETIME = 'datetime'
    RELATIONSHIP = 'relationship'
    MULTIRELATIONSHIP = 'multirelationship'
    PICKLIST = 'picklist'
    MULTIPICKLIST = 'multipicklist'
    BOOLEAN = 'boolean'


class Manifest(NamedTuple):
    extract: str
    extract_label: str
    type: ManifestType
    records: int
    file: str | None

    @property
    def extract_name(self):
        return self.extract.split('.')[1]

    @property
    def extract_component(self):
        return self.extract.split('.')[0]


class Metadata(NamedTuple):
    modified_date: datetime | None
    extract: str
    extract_label: str
    column_name: str
    column_label: str
    type: ColumnType
    length: int | None
    related_extract: str | None

    @property
    def extract_name(self):
        return self.extract.split('.')[1]

    @property
    def extract_component(self):
        return self.extract.split('.')[0]


class DocumentExtract(NamedTuple):
    id: str
    modified_date: datetime
    doc_id: int
    version_id: str
    major_version_number: int
    minor_version_number: int
    type: str
    subtype: str
    classification: str
    source_file: str
    rendition: str


class ObjectExtract(NamedTuple):
    id: str
    modified_date__v: datetime
    name__v: str
    status__v: str
    created_by__v: int
    created_date__v: datetime
    modified_by__v: int
    modified_date__v: datetime
    global_id__sys: str
    link__sys: str


class PicklistExtract(NamedTuple):
    modified_date__v: datetime | None
    object: str
    object_field: str
    picklist_value_name: str
    picklist_value_label: str
    status__v: str
