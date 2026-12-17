.. _writing-precisely.practice.681:

------------------------------------------------------------
Lab69
------------------------------------------------------------

.. highlights:: Purpose

   `Lab69` stores exploration data as plain text files that
   a person can edit with a text editor and a program can
   read without guessing.

   It implements :ref:`writing-precisely.proposition.543`
   through :ref:`writing-precisely.convention.696`. Its
   tokens are drawn from twelve consonants that no reader
   takes for a word.

   A data library holds up to 20,736 data catalogues and 1,728
   attributes; a data catalogue of up to 100,000 records keeps
   the chance of a signature collision below 0.1%.

   This suits investigations, experiments and research whose
   structure changes while they progress.

Definitions
============================================================

.. glossary::
   :sorted:

   Data Library [pr. 681]

      |is| a data library

      |includes|

         - configuration file
         - attribute catalogue
         - data catalogues

      |obeys| must include exactly one configuration file

      .. seealso::

         - :term:`Data Catalogue [pr. 681]`
         - :term:`Data Library [conv. 696]`
         - :term:`Data Library: Attribute Catalogue [pr. 681]`

   Configuration File [pr. 681]

      |is| a `Keel` file

      |contributes| meta data storage

         - in data catalogues
         - in the data library

      .. seealso::

         - :term:`Data Library: Configuration File [pr. 681]`
	 - :ref:`writing-precisely.practice.277`

   Data Library: Configuration File [pr. 681]

      |is| a configuration file

      |contributes| data catalogues: by providing defaults

      |obeys| must be placed in the root of the data library

      .. seealso::

         - :term:`Configuration File [pr. 681]`
         - :term:`Data Library: Attribute Catalogue [pr. 681]`


   Data Library: Attribute Catalogue [pr. 681]

      |is| an attribute catalogue

      |obeys|

         - must be named in the configuration file
         - must be the only attribute catalogue of its data
           library

      .. seealso::

         - :term:`Data Library: Attribute Catalogue [conv. 696]`
         - :term:`Data Library: Configuration File [pr. 681]`



   Data Catalogue [pr. 681]

      |is| a data catalogue

      |includes|

         - configuration file
         - record set

      |obeys|

         - must have a valid data catalogue name
         - must hold its own configuration file

      .. seealso::

         - :term:`Attribute [pr. 681]`
         - :term:`Data Catalogue [conv. 696]`
         - :term:`Data Catalogue: Name [pr. 681]`


   Data Catalogue: Name [pr. 681]

      |is| a data catalogue name

      |obeys|

         - must consist of exactly four characters from the
           signature vocabulary
         - must be drawn at random
	 - must not be reused within the data library

      .. seealso::

         - :term:`Data Catalogue [conv. 696]`
	 - :term:`Data Library [conv. 696]`


   Data Catalogue: Title [pr. 681]

      |is| a data catalogue title

      |obeys| must be kept in the configuration file

      .. seealso::

         - :term:`Data Catalogue: Title [conv. 696]`


   Attribute [pr. 681]

      |is|

         - an attribute file with the `.lab69` extension

      |obeys|

         - must have an attribute code that uses only the
           attribute code vocabulary
         - must use the UTF-8 encoding
         - must not begin with a byte order mark

      .. seealso::

         - :term:`Attribute [conv. 696]`
         - :term:`Attribute: Code [pr. 681]`
         - :term:`Attribute: Separator [pr. 681]`


   Attribute: Separator [pr. 681]

      |is| an attribute separator

      |obeys|

         - must be a line feed (U+000A)
         - may be left out after the last attribute
           instance

      .. seealso::

         - :term:`Attribute: Separator [conv. 696]`


   Attribute: Code [pr. 681]

      |is| an attribute code

      |obeys| must consist of exactly three characters

      .. seealso::

         - :term:`Attribute: Code [conv. 696]`
         - :term:`Attribute: Code -- Vocabulary [pr. 681]`


   Attribute: Code -- Vocabulary [pr. 681]

      |is| an attribute code vocabulary

      |obeys| must be the same as the signature
      vocabulary

      .. seealso::

         - :term:`Attribute: Code -- Vocabulary [conv. 696]`
         - :term:`Signature: Vocabulary [pr. 681]`


   Attribute: Instance [pr. 681]

      |obeys| 

         - must have a unique signature

      |obeys| must be ignored when invalid

      .. seealso::

         - :term:`Attribute: Instance [conv. 696]`
         - :term:`Attribute: Instance -- Signature [conv. 696]`


   Attribute: Instance -- Separator [pr. 681]

      |obeys| must be a single space character (U+0020)

       .. seealso::

         - :term:`Attribute: Instance -- Separator [conv. 696]`


   Signature [pr. 681]

      |obeys| must consist of exactly twelve characters from
      its vocabulary

      .. seealso::

         - :term:`Signature [conv. 696]`
         - :term:`Signature: Vocabulary [pr. 681]`


   Signature: Vocabulary [pr. 681]

      |obeys| must consist of `bcdfhjknpstv`

      .. seealso::

         - :term:`Signature: Vocabulary [conv. 696]`


Methods
============================================================

.. rubric:: Actions

.. glossary::
   :sorted:

   Create [pr. 681]

      - Make instance of ~
      - Confirm that ~ exists
      - Report that ~ is available

   Open [pr. 681]

      - Locate ~
      - Locate included
      - Report that ~ is available

   Read [pr. 681]

      - Locate ~
      - Load the contents of ~ -- as {payload}
      - Make {payload} available 

.. glossary::
   :sorted:

   Data Library: Create [pr. 681]

      |do|

         - make a directory

      |impel| (initialise)

         - configuration file
	 - attribute catalogue

      .. seealso::

	 - :term:`Attribute Catalogue: Initialise [conv. 696]`


   Data Library: Open [pr. 681]

      |do|

         - configuration file: open -- as {conf-data}
	 - attribute catalogue: read name from {conf-data}
	 - data catalogues: read

      |impel|

         - data catalogue: create

      .. seealso::

	 - :term:`Data Catalogue: Create [pr. 681]`


   Attribute Catalogue: Initialise [pr. 681]

      |do|

         - data catalogue name: create random -- as {name}
	 - data library: attribute catalogue -- add with {name}
	 - configuration file: create -- as {conf-file}
	 - configuration file: attribute catalogue -- record {name}

      .. seealso::

         - :term:`Attribute Catalogue: Initialise [conv. 696]`


   Data Catalogue: Create [pr. 681]

      |do|

         - data catalogue name: create random -- as {name}
	 - data library: add with {name}
	 - configuration file: create
	 - configuration file: record {name}

      .. seealso::

         - :term:`Data Catalogue: Create [conv. 696]`


|h.ref|
============================================================

.. rubric:: Basis

- :ref:`writing-precisely.convention.696`
- :ref:`writing-precisely.proposition.543`


|h.page-info|
============================================================

.. include:: tables/page-info.practice.681.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
.. include:: ./variables/guards.txt
