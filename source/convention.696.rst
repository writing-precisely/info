.. _writing-precisely.convention.696:

------------------------------------------------------------
Local Information Storage Model
------------------------------------------------------------

This convention defines a schemaless local information
storage model for the information the structure of which is
not fully known in advance and should be expected to change
or be redefined frequently.

Definitions
============================================================

.. glossary::
   :sorted:

   Attribute Catalog [conv. 696]

      |is| a data catalog

      |contributes| attribute: by registering its
      code, name, definition and data source

      |includes|

         - code attribute
         - name attribute
         - definition attribute
         - data source attribute

      |obeys|

         - must register its own code attribute, name
           attribute, definition attribute and data source
           attribute
         - must be identified by a conforming practice

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Code [conv. 696]`
         - :term:`Attribute: Name [conv. 696]`
         - :term:`Attribute: Definition [conv. 696]`
         - :term:`Attribute Catalog: Code Attribute [conv. 696]`
         - :term:`Attribute Catalog: Name Attribute [conv. 696]`
         - :term:`Attribute Catalog: Definition Attribute [conv. 696]`
         - :term:`Attribute Catalog: Data Source Attribute [conv. 696]`
         - :term:`Attribute: Data Source [conv. 696]`
         - :term:`Data Catalog [conv. 696]`
         - :term:`Data Catalog: Record Set [conv. 696]`


   Attribute Catalog: Code Attribute [conv. 696]

      |is| an attribute

      |obeys| must hold attribute codes as values

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Code [conv. 696]`
         - :term:`Attribute Catalog [conv. 696]`


   Attribute Catalog: Name Attribute [conv. 696]

      |is| an attribute

      |obeys| must hold attribute names as values

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Name [conv. 696]`
         - :term:`Attribute Catalog [conv. 696]`


   Attribute Catalog: Definition Attribute [conv. 696]

      |is| an attribute

      |obeys| must hold attribute definitions as values

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Definition [conv. 696]`
         - :term:`Attribute Catalog [conv. 696]`


   Attribute Catalog: Data Source Attribute [conv. 696]

      |is| a relation attribute

      |obeys| must have the registry catalog as its data
      source

      .. seealso::

         - :term:`Attribute: Data Source [conv. 696]`
         - :term:`Attribute Catalog [conv. 696]`
         - :term:`Registry Catalog [conv. 696]`
         - :term:`Relation Attribute [conv. 696]`


   Attribute: Data Source [conv. 696]

      |is| a data catalog

      |contributes| attribute: by supplying the records
      whose signatures it may hold as values

      |obeys|

         - must be the only data source of its attribute
         - must be registered in the data source
           attribute of the attribute catalog by the
           signature of its record in the registry catalog

      One data catalog may be the ~ of any number of
      attributes. An attribute without a ~ holds values
      of its own.

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute Catalog: Data Source Attribute [conv. 696]`
         - :term:`Data Catalog [conv. 696]`
         - :term:`Registry Catalog [conv. 696]`
         - :term:`Relation Attribute [conv. 696]`
         - :term:`Signature [conv. 696]`


   Attribute: Code [conv. 696]

      |is| a token

      |contributes| attribute: by naming its file

      |obeys|

         - must consist only of characters from the
	   attribute code vocabulary
	 - must have exactly the length that a conforming
           practice defines for attribute codes
	 - must be stable
	 - must be associated with only one attribute name
	 - must be unique in its attribute catalog

      .. seealso::

         - :term:`Attribute: Code -- Vocabulary [conv. 696]`
         - :term:`Attribute: Code -- Stable [conv. 696]`
	 - :term:`Data Catalog [conv. 696]`
	 - :term:`Token [conv. 696]`
	 - :term:`Token: Length [conv. 696]`


   Attribute: Code -- Vocabulary [conv. 696]

      |is| a set of characters

      |contributes| attribute code: by limiting the
      characters it may contain

      |obeys|

         - must contain only characters that are valid in
           file names on every file system
         - must contain only characters that do not depend
           on letter case
         - must contain no digits
         - must be defined by a conforming practice

      .. seealso::

         - :term:`Attribute: Code [conv. 696]`


   Attribute: Name [conv. 696]

      |is| a token

      |contributes| record: by representing the
      attribute when the record is assembled

      |obeys| must be unique in its attribute catalog

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute Catalog [conv. 696]`
	 - :term:`Data Catalog: Record Set -- Record [conv. 696]`
	 - :term:`Token [conv. 696]`


   Data Catalog [conv. 696]

      |is| a directory

      |contributes| data library: by holding one record
      set

      |includes| record set

      |obeys|

         - must include exactly one record set
         - must not be deleted while it is the data source
           of an attribute

      .. seealso::

         - :term:`Data Catalog: Name [conv. 696]`
         - :term:`Data Catalog: Title [conv. 696]`
         - :term:`Data Catalog: Record Set [conv. 696]`
         - :term:`Data Library [conv. 696]`


   Data Catalog: Name [conv. 696]

      |is| a token

      |contributes| data catalog: by naming its
      directory

      |obeys|

         - must be stable, unless a conforming practice
           declares otherwise
         - must contain no digits

      .. important::

	 A conforming practice that gives up stable names
	 accepts that renaming a data catalog also means
	 updating its name in the registry catalog.

      .. seealso::

         - :term:`Data Catalog [conv. 696]`
         - :term:`Data Library: Data Catalog [conv. 696]`
         - :term:`Registry Catalog: Catalog Name Attribute [conv. 696]`
         - :term:`Stable [conv. 696]`
         - :term:`Token [conv. 696]`


   Data Catalog: Title [conv. 696]

      |is| a token

      |contributes| data catalog: by naming it for the
      reader

      |obeys| must be kept within its data library: in
      the registry catalog, or in another form that a
      conforming practice defines

      .. seealso::

         - :term:`Data Catalog [conv. 696]`
         - :term:`Data Catalog: Name [conv. 696]`
         - :term:`Data Library [conv. 696]`
         - :term:`Registry Catalog [conv. 696]`
         - :term:`Token [conv. 696]`


   Attribute: Data Type [conv. 696]

      |is| one of the following:

         - the definition of the attribute, when the
           attribute has one definition
         - all definitions of the attribute, when
           definitions are kept in their own data catalog
         - the structure of its data source, for a
           relation attribute

      |contributes| attribute instance: by verifying
      its value

      .. seealso::

	 - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Data Source [conv. 696]`
         - :term:`Relation Attribute [conv. 696]`
	 - :term:`Attribute: Definition [conv. 696]`
	 - :term:`Attribute: Instance [conv. 696]`
	 - :term:`Attribute: Instance -- Value [conv. 696]`


   Data Library [conv. 696]

      |is| a directory

      |contributes| exploration data: by keeping all
      of it in one place on the local file system

      |includes|

         - attribute catalog
         - registry catalog
         - data catalogs

      |obeys| must be self-contained: nothing needed to
      read its data lies outside it, except what a
      conforming practice defines

      .. seealso::

         - :term:`Data Library: Attribute Catalog [conv. 696]`
         - :term:`Data Library: Data Catalog [conv. 696]`
         - :term:`Data Library: Registry Catalog [conv. 696]`


   Data Library: Attribute Catalog [conv. 696]

      |is| an attribute catalog

      |obeys| must be the only attribute catalog of its
      data library, unless a conforming practice
      declares otherwise

      .. seealso::

         - :term:`Attribute Catalog [conv. 696]`
         - :term:`Data Library [conv. 696]`


   Data Library: Registry Catalog [conv. 696]

      |is| a registry catalog

      |obeys| must be the only registry catalog of its
      data library

      .. seealso::

         - :term:`Data Library [conv. 696]`
         - :term:`Registry Catalog [conv. 696]`


   Data Library: Data Catalog [conv. 696]

      |is| a data catalog

      |obeys| must be named by the naming convention
      shared by all data catalogs of its library, which
      a conforming practice defines

      .. seealso::

         - :term:`Data Catalog [conv. 696]`
         - :term:`Data Catalog: Name [conv. 696]`
         - :term:`Data Library [conv. 696]`


   Relation Catalog [conv. 696]

      |is| a data catalog

      |contributes| record: by connecting it with
      records of other data catalogs in a many-to-many
      relation

      |obeys| must hold only relation attributes

      .. important::

	 A ~ is purely technical: its records carry no
	 information of their own and exist only to connect
	 records of other data catalogs.

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Data Catalog [conv. 696]`
         - :term:`Relation Attribute [conv. 696]`


   Registry Catalog [conv. 696]

      |is| a data catalog

      |contributes|

         - data catalog: by registering its name and
           title
         - attribute data source: by supplying the
           signature through which an attribute points to
           its data source
         - data library: by keeping the description of
           its data catalogs within it

      |includes|

         - catalog name attribute
         - title attribute

      |obeys|

         - must register every data catalog of its data
           library
         - must be identified by a conforming practice

      .. seealso::

         - :term:`Data Catalog [conv. 696]`
         - :term:`Attribute: Data Source [conv. 696]`
         - :term:`Data Catalog: Title [conv. 696]`
         - :term:`Data Library [conv. 696]`
         - :term:`Registry Catalog: Catalog Name Attribute [conv. 696]`
         - :term:`Registry Catalog: Title Attribute [conv. 696]`


   Registry Catalog: Catalog Name Attribute [conv. 696]

      |is| an attribute

      |obeys| must hold data catalog names as values

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Data Catalog: Name [conv. 696]`
         - :term:`Registry Catalog [conv. 696]`


   Registry Catalog: Title Attribute [conv. 696]

      |is| an attribute

      |obeys| must hold data catalog titles as
      values

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Data Catalog: Title [conv. 696]`
         - :term:`Registry Catalog [conv. 696]`


   Relation Attribute [conv. 696]

      |is| an attribute that has a data source

      |contributes|

         - record: by pointing to a record in another
           data catalog
         - relation catalog: by pointing to the records
           of one connected data catalog

      |obeys| must hold signatures of the records of its
      data source as values

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Data Source [conv. 696]`
         - :term:`Relation Catalog [conv. 696]`
         - :term:`Signature [conv. 696]`

   Attribute: Instance -- Separator [conv. 696]

      |is| a token

      |contributes| attribute instance: by separating
      the signature from the value

      |obeys|

         - must not contain characters from the
           signature vocabulary
         - must be defined by a conforming practice
         - must immediately follow the signature
         - must be read only once per attribute
           instance, so that everything after it
           belongs to the value

      .. important::

         The attribute separator is the primary separator:
         it separates attribute instances. The ~ is the
         secondary separator: it separates the parts of
         one attribute instance.

      .. seealso::

         - :term:`Attribute: Separator [conv. 696]`

         - :term:`Attribute: Instance [conv. 696]`
         - :term:`Attribute: Instance -- Signature [conv. 696]`
         - :term:`Attribute: Instance -- Value [conv. 696]`
         - :term:`Signature: Vocabulary [conv. 696]`
	 - :term:`Token [conv. 696]`


   Token [conv. 696]

      |is| one of the following:

         - a single character
	 - a sequence of two or more characters

      |contributes| by making each of the following one
      unit in its context:

         - attribute code
         - attribute name
         - data catalog name
         - data catalog title
         - separator
         - signature

      |obeys| must be treated as one unit: no part of
      it is read on its own

      .. seealso::

         - :term:`Attribute: Code [conv. 696]`
         - :term:`Attribute: Instance -- Separator [conv. 696]`
         - :term:`Attribute: Name [conv. 696]`
         - :term:`Data Catalog: Name [conv. 696]`
         - :term:`Data Catalog: Title [conv. 696]`
         - :term:`Signature [conv. 696]`
         - :term:`Token: Length [conv. 696]`


   Attribute [conv. 696]

      |is| a file in a data catalog

      |contributes| record: by providing values that
      its data type admits

      |includes|

	 - attribute code
	 - attribute name
	 - attribute data type
         - attribute data source, when it has one
         - attribute instances
         - attribute separators

      |obeys|

         - must take its attribute code as its file name
         - must separate its attribute instances with the
           attribute separator

      |obeys| validation rules:

         - must be defined by a conforming practice
         - must be met before the attribute instances are
           read

      .. seealso::

         - :term:`Attribute: Separator [conv. 696]`
         - :term:`Data Catalog [conv. 696]`
         - :term:`Attribute: Data Source [conv. 696]`
         - :term:`Relation Attribute [conv. 696]`
         - :term:`Attribute: Instance [conv. 696]`
	 - :term:`Attribute: Name [conv. 696]`
	 - :term:`Attribute: Code [conv. 696]`


   Attribute: Separator [conv. 696]

      |is| a token

      |contributes| attribute: by separating its
      attribute instances

      |obeys|

         - must be defined by a conforming practice
         - must not appear in a value

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Instance [conv. 696]`
         - :term:`Attribute: Instance -- Separator [conv. 696]`
         - :term:`Attribute: Instance -- Value [conv. 696]`


   Attribute: Instance [conv. 696]

      |is| a part of an attribute delimited by
      attribute separators

      |contributes| record: by holding one of its
      values

      |includes|
      
         - signature
	 - separator
	 - value

      |obeys| validation rules:

         - must be invalid when the separator does not
           immediately follow the signature

      |obeys|

         - must not be added to a record while invalid
         - must be fixed when invalid

      A conforming practice excludes an invalid ~ and
      may also report it.

      .. seealso::

	 - :term:`Attribute [conv. 696]`
	 - :term:`Attribute: Instance -- Separator [conv. 696]`
	 - :term:`Attribute: Instance -- Signature [conv. 696]`
	 - :term:`Attribute: Instance -- Value [conv. 696]`


   Attribute: Definition [conv. 696]

      |is| a statement

      |contributes| attribute data type: by stating
      one rule its values must satisfy

      |obeys|

         - must reveal a rule, criterion or fact about
           the attribute
	 - must provide verifiable information applicable to
           attribute instance values

      .. seealso::

         - :term:`Attribute [conv. 696]`
	 - :term:`Attribute: Instance -- Value [conv. 696]`
	 - :term:`Attribute: Data Type [conv. 696]`


   Attribute: Instance -- Value [conv. 696]

      |is| the data of an attribute instance

      |contributes| record: by stating what is known
      about it for one attribute

      |obeys|

         - must be admitted by the data type of its
           attribute
         - must not be blank
         - must take up the rest of the attribute
           instance after the separator
         - must not contain the attribute separator

      .. seealso::

	 - :term:`Record: Attribute Name -- Null [conv. 696]`

   Record: Attribute Name -- Null [conv. 696]

      |is| an attribute name without an attribute instance

      |contributes| record: by leaving nothing where
      nothing is known

      .. seealso::

         - :term:`Attribute: Instance [conv. 696]`
         - :term:`Data Catalog: Record Set -- Record [conv. 696]`
         - :term:`Record Set: Record -- Attribute Name [conv. 696]`


   Data Catalog: Record Set -- Record [conv. 696]

      |is| a set of attribute instances

      |contributes| record set: by gathering the
      values that share one signature

      |includes|

         - signature
         - attribute instances
         - attribute names

      |obeys| must not be deleted while a relation
      attribute holds its signature

      .. important::

         The system has no schema to keep it together, so
         a deletion that would break a relation is
         stopped.

      .. seealso::

         - :term:`Attribute: Instance -- Value [conv. 696]`
         - :term:`Record Set: Record -- Attribute Instance [conv. 696]`
         - :term:`Record Set: Record -- Attribute Name [conv. 696]`
         - :term:`Record Set: Record -- Signature [conv. 696]`


   Record Set: Record -- Attribute Instance [conv. 696]

      |is| an attribute instance

      |obeys| must carry the signature of the record

      .. seealso::

         - :term:`Attribute: Instance [conv. 696]`
         - :term:`Attribute: Instance -- Signature [conv. 696]`
         - :term:`Data Catalog: Record Set -- Record [conv. 696]`


   Record Set: Record -- Attribute Name [conv. 696]

      |is| an attribute name

      |contributes| record: by marking where nothing is
      known, when its attribute holds no attribute
      instance for the record

      |obeys| must be present for every attribute of
      the data catalog, whether or not the attribute
      holds an attribute instance for the record

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Name [conv. 696]`
         - :term:`Data Catalog: Record Set -- Record [conv. 696]`
         - :term:`Record: Attribute Name -- Null [conv. 696]`


   Signature [conv. 696]

      |is| a token

      |contributes|

         - record: by identifying it within its data
           catalog
         - attribute instance: by tying its value to a
           record

      |obeys|

         - must consist only of characters from the
           signature vocabulary
         - must have exactly the length that a
           conforming practice defines for signatures
         - must be stable
         - must be obtainable without consulting existing
           signatures
         - must be long enough to make an accidental
           collision negligible for the expected number
           of records

      .. seealso::

         - :term:`Attribute: Instance -- Signature [conv. 696]`
         - :term:`Record Set: Record -- Signature [conv. 696]`
         - :term:`Signature: Stable [conv. 696]`
         - :term:`Signature: Vocabulary [conv. 696]`
         - :term:`Token [conv. 696]`
         - :term:`Token: Length [conv. 696]`


   Record Set: Record -- Signature [conv. 696]

      |is| a signature

      |obeys| must be unique across all records of a
      data catalog

      .. seealso::

         - :term:`Data Catalog [conv. 696]`
         - :term:`Data Catalog: Record Set -- Record [conv. 696]`
         - :term:`Signature [conv. 696]`


   Attribute: Instance -- Signature [conv. 696]

      |is| a signature

      |obeys|

         - must appear in no more than one attribute
           instance of its attribute

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Instance [conv. 696]`
         - :term:`Attribute: Instance -- Separator [conv. 696]`
         - :term:`Signature [conv. 696]`


   Token: Length [conv. 696]

      |is| a number

      |contributes|

         - attribute code: by fixing how many characters
           it has
         - signature: by fixing how many characters it
           has

      .. seealso::

         - :term:`Attribute: Code [conv. 696]`
         - :term:`Signature [conv. 696]`
	 - :term:`Token [conv. 696]`


   Data Catalog: Record Set [conv. 696]

      |is| a set

      |contributes| data catalog: by deciding which
      records belong in it

      |includes|

         - records

      |obeys|

         - must exist within one data catalog
         - must hold records of one kind only

      .. seealso::

	 - :term:`Data Catalog [conv. 696]`
	 - :term:`Data Catalog: Record Set -- Record [conv. 696]`
	 - :term:`Record Set: Record -- Signature [conv. 696]`

   Signature: Vocabulary [conv. 696]

      |is| a set of unique non-whitespace characters

      |contributes| signature: by limiting the
      characters it may contain

      |obeys|

         - must contain no digits
         - must be defined by a conforming practice

      .. important::

         A token made only of digits is easily read as a
         number: tools drop its leading zeros, and people
         and agents assume an order that the token must not
         have.

      .. seealso::

         - :term:`Attribute: Instance -- Separator [conv. 696]`
         - :term:`Signature [conv. 696]`


   Stable [conv. 696]

      |is| a property

      |contributes| by keeping references to each of the
      following valid while the data changes:

         - attribute code
         - data catalog name
         - signature

      |obeys| must not be associated with any meaningful
      information, so that there is never a reason to
      update it when the data changes

      .. seealso::

         - :term:`Attribute: Code -- Stable [conv. 696]`
         - :term:`Data Catalog: Name [conv. 696]`
         - :term:`Signature: Stable [conv. 696]`


   Attribute: Code -- Stable [conv. 696]

      |is| the stable property of an attribute code

      |contributes| attribute: by letting its name
      change without renaming its file

      .. seealso::

         - :term:`Attribute Catalog [conv. 696]`
         - :term:`Attribute: Code [conv. 696]`
         - :term:`Attribute: Name [conv. 696]`
	 - :term:`Data Catalog [conv. 696]`
	 - :term:`Stable [conv. 696]`


   Signature: Stable [conv. 696]

      |is| the stable property of a signature

      |contributes| relation catalog: by keeping
      connections valid while records change

      .. seealso::

         - :term:`Signature [conv. 696]`
         - :term:`Stable [conv. 696]`
         - :term:`Relation Attribute [conv. 696]`
         - :term:`Relation Catalog [conv. 696]`

Methods
============================================================

.. glossary::
   :sorted:

   Organize Data [conv. 696]

      1. data library: initialize
      #. attribute catalog: initialize and set up
      #. registry catalog: initialize and set up
      #. data catalogs: create
      #. attributes: register
      #. attributes: create
      #. attribute instances: add
      #. relation catalogs: create for each many-to-many
         relation

      .. seealso::

         - :term:`Attribute: Create [conv. 696]`
         - :term:`Attribute Catalog: Initialize [conv. 696]`
         - :term:`Attribute Catalog: Set Up [conv. 696]`
         - :term:`Attribute Instance: Add [conv. 696]`
         - :term:`Data Catalog: Create [conv. 696]`
         - :term:`Data Library: Initialize [conv. 696]`
         - :term:`Registry Catalog: Initialize [conv. 696]`
         - :term:`Registry Catalog: Set Up [conv. 696]`
         - :term:`Relation Catalog: Create [conv. 696]`


   Data Library: Initialize [conv. 696]

      1. data library: create


   Attribute Catalog: Initialize [conv. 696]

      |do|

         - data library: check that it has been initialized
         - attribute catalog: create in the data library

      .. seealso::

         - :term:`Data Library: Initialize [conv. 696]`


   Attribute Catalog: Set Up [conv. 696]

      1. attribute codes: construct for the code, name,
         definition and data source attributes
      #. attributes: create the code, name, definition
         and data source attributes
      #. attribute codes: add to the code attribute, one
         record for each of the four attributes
      #. attribute names: add to the name attribute, for
         the same records
      #. attribute definitions: add to the definition
         attribute, for the same records

      .. seealso::

         - :term:`Attribute: Create [conv. 696]`
         - :term:`Attribute Code: Construct [conv. 696]`
         - :term:`Attribute Instance: Add [conv. 696]`


   Registry Catalog: Initialize [conv. 696]

      1. registry catalog: create in the data library


   Registry Catalog: Set Up [conv. 696]

      1. attributes: register the catalog name attribute
         and the title attribute
      #. attributes: create the catalog name attribute
         and the title attribute
      #. data catalogs: register the registry catalog and
         the attribute catalog
      #. attribute instance: add to the data source
         attribute, making the registry catalog the data
         source of the data source attribute

      .. seealso::

         - :term:`Attribute: Create [conv. 696]`
         - :term:`Attribute Instance: Add [conv. 696]`


   Data Catalog: Create [conv. 696]

      1. data catalog name: choose by the naming
         convention of the conforming practice
      #. data catalog: add to the data library under that
         name
      #. data catalog: register


   Attribute: Create [conv. 696]

      1. attribute: add to its data catalog under its
         attribute code


   Attribute Instance: Add [conv. 696]

      1. signature: find the signature of the record, or
         construct one for a new record
      #. value: verify against the data type of the
         attribute
      #. attribute instance: compose from that signature,
         the separator and the value
      #. attribute instance: add to the attribute after
         an attribute separator, unless the attribute
         already holds an attribute instance with that
         signature

      .. seealso::

         - :term:`Signature: Construct [conv. 696]`


   Relation Catalog: Create [conv. 696]

      1. data catalog: create
      #. relation attributes: register, one for each
         connected data catalog
      #. relation attributes: create

      .. seealso::

         - :term:`Attribute: Create [conv. 696]`
         - :term:`Data Catalog: Create [conv. 696]`


   Attribute Code: Construct [conv. 696]

      1. attribute code: draw at random from the
         attribute code vocabulary
      #. attribute code: draw again while the code
         attribute already holds it


   Signature: Construct [conv. 696]

      1. signature: draw at random from the signature
         vocabulary


   Attribute: Validate [conv. 696]

      1. validation rules: apply each to the attribute
      #. attribute: treat as invalid when one of them is
         not met


   Attribute Instance: Validate [conv. 696]

      1. validation rules: apply each to the attribute
         instance
      #. attribute instance: treat as invalid when one of
         them is not met


   Attribute: Read [conv. 696]

      1. attribute: validate
      #. attribute instances: read
      #. attribute instances: validate

      .. seealso::

         - :term:`Attribute Instance: Validate [conv. 696]`
         - :term:`Attribute: Validate [conv. 696]`


   Value: Read [conv. 696]

      1. attribute: read
      #. attribute instance: find the one that carries
         the signature of the record
      #. value: take from that attribute instance, or
         take nothing when the attribute holds no
         attribute instance for the record

      .. seealso::

         - :term:`Attribute: Read [conv. 696]`


   Record: Read [conv. 696]

      1. attributes: read every attribute of the data
         catalog
      #. attribute names: look up in the attribute
         catalog by attribute code
      #. values: take, for each attribute, the one that
         carries the signature of the record
      #. record: assemble from the signature, the
         attribute names and the values, leaving nothing
         under an attribute name that has no value

      .. seealso::

         - :term:`Attribute: Read [conv. 696]`
         - :term:`Value: Read [conv. 696]`


   Record Set: Read [conv. 696]

      1. attributes: read every attribute of the data
         catalog
      #. signatures: collect from all their attribute
         instances
      #. records: read one for each signature

      .. seealso::

         - :term:`Attribute: Read [conv. 696]`
         - :term:`Record: Read [conv. 696]`



|h.ref|
============================================================

:ref:`writing-precisely.proposition.543`


|h.page-info|
============================================================

.. include:: tables/page-info.convention.696.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
