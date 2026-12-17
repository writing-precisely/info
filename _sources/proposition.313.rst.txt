.. _writing-precisely.proposition.313:

------------------------------------------------------------
Simple Data Storage Model
------------------------------------------------------------

Plain text can carry structured data that a person writes
by hand and lets its structure grow as the information
accumulates. The established formats add syntax for each
new capability (quoting, escaping, brackets, types), and
that syntax demands attention the writer should give to
the data.

.. highlights:: Opportunity

   Can a minimalistic data storage model:

      - provide features comparable to those of established
        plain text formats, such as JSON, YAML and TOML:
        named values, lists and nested structures?
      - offer extra features that arise purely by reasoning
        about its vocabulary?


   The `simple data storage model` builds every capability
   from the smallest possible vocabulary: a name, a value
   and two separators. These elements are arranged in layers
   that only add to one another. The writer gets less syntax
   and the parser takes on the complexity.

Capabilities
============================================================

1. While recording information, I can tell at once whether
   it fits the model, without having to weigh which of many
   possible structures would represent it best.
2. While my understanding of the information grows, I can
   group what I have already written, without having to
   rewrite it.
3. While reading or editing data, I can use any plain text
   editor, without having to use tools that the data
   depends on.
4. While writing a value, I can use any character except
   the one that ends a record, and start it with any
   character except the one that ends a name, without
   having to quote, escape or close anything.
5. While the data needs more structure, I can read it at a
   higher layer, without having to change what is already
   written.
6. While building a parser, I can support only the lowest
   layer my data needs, without having to implement the
   whole model.
7. While choosing an implementation, I can see from its
   catalogue what it supports and how it handles every
   possible record, without having to read its parser.
8. While moving data between reading, writing and storage,
   I can change how it is spelled, without having to accept
   any loss of data.
9. While implementing the model, I can choose concrete
   separators and settle what the model leaves open, either
   directly or by building on another implementation,
   without having to change any meaning that the model
   defines.


Assumptions
============================================================

1. Concepts and capabilities must be defined first, and
   syntax applied to them afterwards.
2. All data must be plain text: everything in it is
   characters, so the model has no data types. Whether a
   value is valid belongs to the contract between the
   producer and the consumer of the data.
3. Every combination of the elements must receive the
   interpretation that the logic of the model can extract
   from it, and no other. A combination from which no
   meaning can be extracted, such as a name and a value with
   no separator between them, has none. For the same reason
   missing data has no representation: the absence of a
   name or a value already has a role in the structure.
4. Tools may add capabilities, but never obligations for the
   writer, such as quoting, escaping or closing brackets.
5. Each layer is bounded by the value it brings, and needs
   no more parser state than that value requires: layer 1
   brings named values and lists, and needs to know only
   whether a sequence is open; layer 2 brings structure,
   sequences that mix named and unnamed members and
   sequences nested in one another, together with comments
   that explain them, and needs the stack of open
   sequences.
6. Each layer may only add: data valid at one layer must be
   valid, with the same meaning, at every higher layer. A
   lower layer therefore leaves without meaning every
   spelling that a higher layer defines.
7. Converting data between modes of presentation must never
   lose data: two spellings of the same records are the same
   data.


|h.ref|
============================================================

:ref:`writing-precisely.perspective.580`

|h.page-info|
============================================================

.. include:: tables/page-info.proposition.313.txt

.. include:: ./variables/common.txt
.. include:: ./variables/names.txt
