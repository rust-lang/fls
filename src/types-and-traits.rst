.. SPDX-License-Identifier: MIT OR Apache-2.0
   SPDX-FileCopyrightText: The Ferrocene Developers

.. default-domain:: spec

.. _fls_vgb6ev541b2r:

Types and Traits
================

.. _fls_kwsBxMQNTRnL:

Types
-----

.. rubric:: Syntax

.. syntax::

   TypeSpecification ::=
       ImplTraitTypeSpecification
     | TraitObjectTypeSpecification
     | TypeSpecificationWithoutBounds

   TypeSpecificationList ::=
       TypeSpecification ($$,$$ TypeSpecification)* $$,$$?

   TypeSpecificationWithoutBounds ::=
       ArrayTypeSpecification
     | FunctionPointerTypeSpecification
     | ImplTraitTypeSpecificationOneBound
     | InferredType
     | MacroInvocation
     | NeverType
     | ParenthesizedTypeSpecification
     | QualifiedTypePath
     | RawPointerTypeSpecification
     | ReferenceTypeSpecification
     | SliceTypeSpecification
     | TraitObjectTypeSpecificationOneBound
     | TupleTypeSpecification
     | TypePath

   TypeAscription ::=
       $$:$$ TypeSpecification

.. rubric:: Legality Rules

:dp:`fls_4rhjpdu4zfqj`
A :t:`type` defines a set of :t:`[value]s` and a set of operations that act on
those :t:`[value]s`.

:dp:`fls_0yaYKnFrJkhG`
A :t:`local type` is a :t:`type` that is defined in the current :t:`crate`.

.. _fls_963gsjp2jas2:

Type Classification
-------------------

.. informational-section::

.. rubric:: Legality Rules

:dp:`fls_c4xe3pkn0n3o`
:t:`[Type]s` are organized in the following categories:

* :dp:`fls_69zyas59o8ff`
  :t:`[Scalar type]s`

  * :dp:`fls_65hcyqizo1da`
    :c:`Bool` :t:`type`

  * :dp:`fls_zge99l49az8w`
    :c:`Char` :t:`type`

  * :dp:`fls_vizoconv3ir`
    :t:`[Numeric type]s`

    * :dp:`fls_ne6bgnh1eyrj`
      :t:`Floating-point type`

    * :dp:`fls_jvj8l8366kl2`
      :t:`Integer type`

* :dp:`fls_eek1jn1rwjh9`
  :t:`[Sequence type]s`

  * :dp:`fls_s0aduyvz4i7f`
    :t:`[Array type]s`

  * :dp:`fls_zb5e79ai7w5i`
    :t:`[Slice type]s`

  * :dp:`fls_yjp19vt46asy`
    :c:`Str` :t:`type`

  * :dp:`fls_xflj5df6upc7`
    :t:`[Tuple type]s`

* :dp:`fls_u43jnp9jnw29`
  :t:`[Abstract data type]s`

  * :dp:`fls_lric8bf631nw`
    :t:`[Enum type]s`

  * :dp:`fls_98djh9avlqc0`
    :t:`[Struct type]s`

  * :dp:`fls_b3ymsm8dmo4`
    :t:`[Union type]s`

* :dp:`fls_9x5atvhdq0j2`
  :t:`[Function type]s`

  * :dp:`fls_n5rgqgnxk9to`
    :t:`[Closure type]s`

  * :dp:`fls_s7ndqc5sizdy`
    :t:`[Function item type]s`

* :dp:`fls_jrohsv7hx7yw`
  :t:`[Pointer type]s`

  * :dp:`fls_bw8zutjcteki`
    :t:`[Raw pointer type]s`

  * :dp:`fls_nqezuc9u6wpn`
    :t:`[Reference type]s`

* :dp:`fls_1kg1mknf4yx7`
  :t:`[Function pointer type]s`

* :dp:`fls_lh52q6f6snfh`
  :t:`[Trait type]s`

  * :dp:`fls_qqg0uixrd1a4`
    :t:`[Impl trait type]s`

  * :dp:`fls_b8ecqp2argmn`
    :t:`[Trait object type]s`

* :dp:`fls_m5vtcars8aga`
  Other :t:`[type]s`

  * :dp:`fls_lw38557rqikt`
    :t:`[Inferred type]s`

  * :dp:`fls_jxn63ow9xby3`
    :t:`Never type`

  * :dp:`fls_a81tweobvm0p`
    :t:`[Parenthesized type]s`

.. _fls_id66vnaqw0zt:

Scalar Types
------------

.. _fls_tiqp1gxf116z:

Bool Type
~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_h5994su1yft3`
:c:`Bool` is a :t:`type` whose :t:`[value]s` denote the truth :t:`[value]s` of
logic and Boolean algebra.

:dp:`fls_v8atmrwz6wzk`
:t:`Type` :c:`bool` appears in the :t:`language prelude` under the name
``bool``.

:dp:`fls_iye7ho2ynyhn`
Boolean :t:`value` ``false`` has bit pattern ``0x00``. Boolean :t:`value`
``true`` has bit pattern ``0x01``.

:dp:`fls_7nd5tixyqir8`
The following operations are defined on :t:`type` :c:`bool`:

:dp:`fls_w2dzqq54fjhb`
**Logical not**

.. list-table::

   * - :dp:`fls_ufmd38hi9t9y`
     - **a**
     - **!a**
   * - :dp:`fls_5allcjkjnon2`
     - ``true``
     - ``false``
   * - :dp:`fls_3bibysz95ktn`
     - ``false``
     - ``true``

:dp:`fls_fxq19dqtmifj`
**Logical and**

.. list-table::

   * - :dp:`fls_drhpcwoblcux`
     - **a**
     - **b**
     - **a & b**
   * - :dp:`fls_v86qrsqcs3nd`
     - ``true``
     - ``true``
     - ``true``
   * - :dp:`fls_dd49lb2k3erc`
     - ``true``
     - ``false``
     - ``false``
   * - :dp:`fls_t6ef5x4x5poi`
     - ``false``
     - ``true``
     - ``false``
   * - :dp:`fls_kqtgjgn1hqrj`
     - ``false``
     - ``false``
     - ``false``

:dp:`fls_ws15ilzf8n6z`
**Logical or**

.. list-table::

   * - :dp:`fls_ni4mgq3mouek`
     - **a**
     - **b**
     - **a | b**
   * - :dp:`fls_6c9ax4qsr1gy`
     - ``true``
     - ``true``
     - ``true``
   * - :dp:`fls_sqcgvpr4egtx`
     - ``true``
     - ``false``
     - ``true``
   * - :dp:`fls_9ys0itbp4okd`
     - ``false``
     - ``true``
     - ``true``
   * - :dp:`fls_b46gbyid15zx`
     - ``false``
     - ``false``
     - ``false``

:dp:`fls_f8ag276ecbze`
**Logical exclusive or (xor)**

.. list-table::

   * - :dp:`fls_twwjcrcfirdi`
     - **a**
     - **b**
     - **a ^ b**
   * - :dp:`fls_wovu7330vdrq`
     - ``true``
     - ``true``
     - ``false``
   * - :dp:`fls_7xopdco6iy74`
     - ``true``
     - ``false``
     - ``true``
   * - :dp:`fls_nb5cb6en2p5w`
     - ``false``
     - ``true``
     - ``true``
   * - :dp:`fls_gd28wfcfs2pv`
     - ``false``
     - ``false``
     - ``false``

:dp:`fls_67a7p57nzbul`
**Equality**

.. list-table::

   * - :dp:`fls_cq0qunw51m94`
     - **a**
     - **b**
     - **a == b**
   * - :dp:`fls_o1e4tnh7v3db`
     - ``true``
     - ``true``
     - ``true``
   * - :dp:`fls_6vnv3ygisjr`
     - ``true``
     - ``false``
     - ``false``
   * - :dp:`fls_s6m9abmmtc9i`
     - ``false``
     - ``true``
     - ``false``
   * - :dp:`fls_s19vu65z96y5`
     - ``false``
     - ``false``
     - ``true``

:dp:`fls_2d4aqspw0wlt`
**Greater than**

.. list-table::

   * - :dp:`fls_msjo2zd67zn1`
     - **a**
     - **b**
     - **a > b**
   * - :dp:`fls_w1oti03tm1y6`
     - ``true``
     - ``true``
     - ``false``
   * - :dp:`fls_9gqd7eevbknt`
     - ``true``
     - ``false``
     - ``true``
   * - :dp:`fls_r4o2rmhqg4br`
     - ``false``
     - ``true``
     - ``false``
   * - :dp:`fls_1n7p6ij1dpm`
     - ``false``
     - ``false``
     - ``false``

:dp:`fls_4x27kfiodb8`
Operation ``a != b`` is equivalent to ``!(a == b)``.

:dp:`fls_me6bf9m2ypt`
Operation ``a >= b`` is equivalent to ``a == b | a > b``.

:dp:`fls_2j659ns8wop4`
Operation ``a < b`` is equivalent to ``!(a >= b)``.

:dp:`fls_d09l2rl0161l`
Operation ``a <= b`` is equivalent to ``a == b | a < b``.

.. rubric:: Undefined Behavior

:dp:`fls_2sd39mj05mb9`
It is a :t:`validity invariant` for a :t:`value` of :t:`type` :c:`bool` to have
a bit pattern of ``0x00`` and ``0x01``.

.. _fls_wrvjizrqf3po:

Char Type
~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_vnwbs0exbwcn`
:c:`Char` is a :t:`type` whose :t:`[value]s` are represented as a 32-bit
unsigned word in the 0x000 - 0xD7FF or the 0xE000 - 0x10FFFF inclusive ranges
of :t:`Unicode`.

.. rubric:: Undefined Behavior

:dp:`fls_juysxea25owj`
It is a :t:`validity invariant` for a :t:`value` of :t:`type` :c:`char` to be
inside the 0x000 - 0xD7FF or the 0xE000 - 0x10FFFF inclusive ranges of
:t:`Unicode`.

.. _fls_qwljwqr07slp:

Numeric Types
~~~~~~~~~~~~~

.. _fls_b4xporvr64s:

Floating Point Types
^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_30yny2xb9b6b`
:t:`Type` :c:`f32` is equivalent to the IEEE 754-2008 binary32 :t:`type`.

:dp:`fls_yqflrq9s6p6n`
:t:`Type` :c:`f64` is equivalent to the IEEE 754-2008 binary64 :t:`type`.

.. rubric:: Dynamic Semantics

:dp:`fls_nuFAwLHOdQBx`
Operations on values of :t:`[floating point type]s` may not preserve the sign bit in case of the value being a IEEE floating-point ``NaN``.

.. _fls_3qnpv2z7yjil:

Integer Types
^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_cokwseo3nnr`
:t:`[Unsigned integer type]s` define the following inclusive ranges over the
domain of whole numbers:

.. list-table::

   * - :dp:`fls_vk1skn6ek36u`
     - **Type**
     - **Minimum**
     - **Maximum**
   * - :dp:`fls_iikexw8ps6mk`
     - :c:`u8`
     - 0
     - 2\ :sup:`8` - 1
   * - :dp:`fls_cavasxxlgs7g`
     - :c:`u16`
     - 0
     - 2\ :sup:`16` - 1
   * - :dp:`fls_7sx92xsjx3pl`
     - :c:`u32`
     - 0
     - 2\ :sup:`32` - 1
   * - :dp:`fls_q9f95uet7gq4`
     - :c:`u64`
     - 0
     - 2\ :sup:`64` - 1
   * - :dp:`fls_yjb3kzijd19v`
     - :c:`u128`
     - 0
     - 2\ :sup:`128` - 1

:dp:`fls_75lntwhg20l`
:t:`Type` :c:`usize` has the same number of bits as the platform's
:t:`pointer type`, and is at least 16-bits wide.

:dp:`fls_p2shoji3xg5a`
:t:`[Signed integer type]s` define the following inclusive ranges over the
domain of whole numbers:

.. list-table::

   * - :dp:`fls_fsyt05u9y4sl`
     - **Type**
     - **Minimum**
     - **Maximum**
   * - :dp:`fls_p9ffvtajr832`
     - :c:`i8`
     - \- (2\ :sup:`7`)
     - 2\ :sup:`7` - 1
   * - :dp:`fls_j6xan9f8udw7`
     - :c:`i16`
     - \- (2\ :sup:`15`)
     - 2\ :sup:`15` - 1
   * - :dp:`fls_4t39p3ibkzu7`
     - :c:`i32`
     - \- (2\ :sup:`31`)
     - 2\ :sup:`31` - 1
   * - :dp:`fls_egfoxke0lzje`
     - :c:`i64`
     - \- (2\ :sup:`63`)
     - 2\ :sup:`63` - 1
   * - :dp:`fls_4c4qpel1tbqs`
     - :c:`i128`
     - \- (2\ :sup:`127`)
     - 2\ :sup:`127` - 1

:dp:`fls_t9oyfmgqka6u`
:t:`Type` :c:`isize` has the same number of bits as the platform's
:t:`pointer type`, and is at least 16-bits wide.

.. _fls_fbchw64p6n2x:

Sequence Types
--------------

.. _fls_uj0kpjwyld60:

Array Types
~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   ArrayTypeSpecification ::=
       $$[$$ ElementType $$;$$ SizeOperand $$]$$

   ElementType ::=
       TypeSpecification

.. rubric:: Legality Rules

:dp:`fls_fx7b3qv3ghca`
An :t:`array type` is a :t:`sequence type` that represents a fixed sequence
of elements.

:dp:`fls_pkts1p2dnxo`
The :t:`element type` shall be a :t:`fixed sized type`.

:dp:`fls_imr2jx6cbuzq`
The :t:`size operand` shall be a :t:`constant expression`
or an :t:`inferred constant`.

:dp:`fls_r8nqxry2dlww`
The :t:`type` of the :t:`size operand`, after any applicable :t:`type coercion`, shall be :t:`type` :c:`usize`.

.. rubric:: Examples

:dp:`fls_9vjijqi9w8wn`
An array type in the context of a let statement:

.. code-block:: rust

   let array: [i32; 3] = [1, 2, 3];

.. _fls_vpbikb73dw4k:

Slice Types
~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   SliceTypeSpecification ::=
       $$[$$ ElementType $$]$$

.. rubric:: Legality Rules

:dp:`fls_ftvua2hlvr08`
A :t:`slice type` is a :t:`sequence type` that provides a view into a sequence
of elements.

:dp:`fls_acgtczhk8ci0`
The :t:`element type` shall be a :t:`fixed sized type`.

:dp:`fls_5gl67ftc3m21`
A :t:`slice type` is a :t:`dynamically sized type`.

.. rubric:: Examples

:dp:`fls_nsny832ap4v1`
A slice type in the context of a let statement:

.. code-block:: rust

   let array: [i32; 3] = [1, 2, 3];
   let slice: &[i32] = &array[0..1];

.. _fls_4agmmu5al6gt:

Str Type
~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_wlnoq1qoq2kr`
:c:`Str` is a :t:`sequence type` that represents a :t:`slice` of 8-bit unsigned
bytes.

:dp:`fls_1xa6fas6laha`
:t:`Type` :c:`str` is a :t:`dynamically sized type`.

:dp:`fls_yu7r2077n9m7`
A :t:`value` of :t:`type` :c:`str` shall denote a valid UTF-8 sequence of
characters.

.. rubric:: Undefined Behavior

:dp:`fls_wacoqrtzvrwu`
It is a :t:`safety invariant` for a :t:`value` of :t:`type` :c:`str` to denote
a valid UTF-8 sequence of characters.

.. _fls_4ckl3n2ko3i4:

Tuple Types
~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   TupleTypeSpecification ::=
       $$($$ TupleFieldList? $$)$$

   TupleFieldList ::=
       TupleField ($$,$$ TupleField)* $$,$$?

   TupleField ::=
       TypeSpecification

.. rubric:: Legality Rules

:dp:`fls_bn7wmf681ngt`
A :t:`tuple type` is a :t:`sequence type` that represents a heterogeneous list
of other :t:`[type]s`.

:dp:`fls_s9a36zsrfqew`
If the :t:`type` of a :t:`tuple field` is a :t:`dynamically-sized type`, then
the :t:`tuple field` shall be the last :t:`tuple field` in the
:s:`TupleFieldList`.

.. rubric:: Examples

.. code-block:: rust

   ()
   (char,)
   (i32, f64, Vec<String>)

.. _fls_wdec78luqh5b:

Abstract Data Types
-------------------

.. _fls_szibmtfv117b:

Enum Types
~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   EnumDeclaration ::=
       $$enum$$ Name GenericParameterList? WhereClause? $${$$ EnumVariantList? $$}$$

   EnumVariantList ::=
       EnumVariant ($$,$$ EnumVariant)* $$,$$?

   EnumVariant ::=
       OuterAttributeOrDoc* VisibilityModifier? Name EnumVariantKind?

   EnumVariantKind ::=
       DiscriminantInitializer
     | RecordStructFieldList
     | TupleStructFieldList

   DiscriminantInitializer ::=
       $$=$$ Expression

.. rubric:: Legality Rules

:dp:`fls_gbdd37seqoab`
An :t:`enum type` is an :t:`abstract data type` that contains
:t:`[enum variant]s`.

:dp:`fls_il9a1olqmu38`
A :t:`zero-variant enum type` has no :t:`[value]s`. Unlike the :t:`never type`, an :t:`expression` of a :t:`zero-variant enum type` does not undergo :t:`type coercion` or :t:`never type adjustment` to other :t:`[type]s`.

:dp:`fls_wQTFwl88VujQ`
An :t:`enum variant` is a :t:`construct` that declares one of the
possible variations of an :t:`enum`.

:dp:`fls_g5qle7xzaoif`
The :t:`name` of an :t:`enum variant` shall be unique within the related
:s:`EnumDeclaration`.

:dp:`fls_t4yeovFm83Wo`
A :t:`discriminant` is an opaque integer that identifies an :t:`enum variant`.

:dp:`fls_hp5frc752dam`
A :t:`discriminant initializer` shall be specified only when all :t:`[enum
variant]s` appear without an :s:`EnumVariantKind`.

:dp:`fls_pijczoq4k9ij`
The :t:`type` of the :t:`expression` of a :t:`discriminant initializer`, after any applicable :t:`type coercion`, shall be either:

* :dp:`fls_x7nh42on06bg`
  The :t:`type` of the :t:`primitive representation` specified by :t:`attribute`
  :c:`repr`, or

* :dp:`fls_duqbzvpuehvv`
  :t:`Type` :c:`isize`.

:dp:`fls_ly183pj4fkgh`
The :t:`value` of the :t:`expression` of a :t:`discriminant initializer` shall
be a :t:`constant expression`.

:dp:`fls_w7sggezgq9o4`
The :t:`value` of a :t:`discriminant` of an :t:`enum variant` is determined
as follows:

#. :dp:`fls_93l5o6qar5p2`
   If the :t:`enum variant` contains a :t:`discriminant initializer`, then the
   :t:`value` is the value of its :t:`expression`.

#. :dp:`fls_t36rk3wikq28`
   Otherwise, if the :t:`enum variant` is the first :t:`enum variant` in the
   :s:`EnumVariantList`, then the :t:`value` is zero.

#. :dp:`fls_8ajw5trd23wi`
   Otherwise the :t:`value` is one greater than the :t:`value` of the
   :t:`discriminant` of the previous :t:`enum variant`.

:dp:`fls_w9xj26ej869w`
It is a static error if two :t:`[enum variant]s` have :t:`[discriminant]s`
with the same :t:`value`.

:dp:`fls_wqbuof7kxsrg`
It is a static error if the :t:`value` of a :t:`discriminant` exceeds the
maximum :t:`value` of the :t:`type` of the :t:`expression` of a :t:`discriminant
initializer`.

.. rubric:: Undefined Behavior

:dp:`fls_f046du2fkgr6`
It is a :t:`validity invariant` for a :t:`value` of an :t:`enum type` to have a
:t:`discriminant` specified by the :t:`enum type`.

.. rubric:: Examples

.. code-block:: rust

   enum ZeroVariantEnumType {}

   enum Animal {
      Cat,
      Dog(String),
      Otter { name: String, weight: f64, age: u8 }
   }

   enum Discriminants {
       First,       // The discriminant is 0.
       Second,      // The discriminant is 1.
       Third = 12,  // The discriminant is 12.
       Fourth,      // The discriminant is 13.
       Fifth = 34,  // The discriminant is 34.
       Sixth        // The discriminant is 35.
   }

.. _fls_9ucqbbd0s2yo:

Struct Types
~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   StructDeclaration ::=
       RecordStructDeclaration
     | TupleStructDeclaration
     | UnitStructDeclaration

   RecordStructDeclaration ::=
       $$struct$$ Name GenericParameterList? WhereClause? RecordStructFieldList

   RecordStructFieldList ::=
       $${$$ (RecordStructField ($$,$$ RecordStructField)* $$,$$?)? $$}$$

   RecordStructField ::=
       OuterAttributeOrDoc* VisibilityModifier? Name TypeAscription

   TupleStructDeclaration ::=
       $$struct$$ Name GenericParameterList? TupleStructFieldList WhereClause? $$;$$

   TupleStructFieldList ::=
       $$($$ (TupleStructField ($$,$$ TupleStructField)* $$,$$?)? $$)$$

   TupleStructField ::=
       OuterAttributeOrDoc* VisibilityModifier? TypeSpecification

   UnitStructDeclaration ::=
       $$struct$$ Name GenericParameterList? WhereClause? $$;$$

.. rubric:: Legality Rules

:dp:`fls_g1azfj548136`
A :t:`struct type` is an :t:`abstract data type` that is a product of other
:t:`[type]s`.

:dp:`fls_r885av95eivp`
The :t:`name` of a :t:`record struct field` shall be unique within the
related :s:`RecordStructDeclaration`.

:dp:`fls_auurdv1zvzb`
If the :t:`type` of a :t:`record struct field` is a :t:`dynamically sized type`,
then the :t:`record struct field` shall be the last :t:`record struct field` in
the :s:`RecordStructFieldList`.

:dp:`fls_vce7w0904du5`
If the :t:`type` of a :t:`tuple struct field` is a :t:`dynamically sized type`,
then the :t:`tuple struct field` shall be the last :t:`tuple struct field` in
the :s:`TupleStructFieldList`.

.. rubric:: Examples

.. code-block:: rust

   struct UnitStruct;

   struct AnimalRecordStruct {
       name: String,
       weight: f64,
       age: u8
   }

   struct AnimalTupleStruct (
       String,
       f64,
       u8
   );

.. _fls_fmdn7n7s413d:

Union Types
~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   UnionDeclaration ::=
       $$union$$ Name GenericParameterList? WhereClause? RecordStructFieldList

.. rubric:: Legality Rules

:dp:`fls_nskmnzq95yqm`
A :t:`union type` is an :t:`abstract data type` that is a sum of other
:t:`[type]s`.

:dp:`fls_I5fN5Fmo5CyK`
A :t:`union` without any :t:`[union field]s` is rejected, but may still be consumed by
:t:`[macro]s`.

:dp:`fls_1caus8ybmfli`
The :t:`name` of a :t:`union field` shall be unique within the related
:s:`RecordStructDeclaration`.

:dp:`fls_ZJG2Q6lJYXhY`
The :t:`type` of a :t:`union field` shall be either:

* :dp:`fls_hLTnHnZuaHve`
  A :t:`copy type`, or

* :dp:`fls_JWgSckDtN13c`
  A :t:`mutable reference type`, or

* :dp:`fls_sXZknxozJxtC`
  :std:`core::mem::ManuallyDrop`, or

* :dp:`fls_vgNK01SXacnx`
  A :t:`tuple type` whose :t:`[tuple field]s`' :t:`[type]s` are all valid
  :t:`union field` :t:`[type]s`, or

* :dp:`fls_bQhh3zHAKjSu`
  An :t:`array type` whose :t:`element type` is a valid :t:`union field`
  :t:`[type]s`.

.. rubric:: Examples

.. code-block:: rust

   union LeafNode {
       int: i32,
       float: f32,
       double: f64
   }

.. _fls_hbbek3z4wtcs:

Function Types
--------------

.. _fls_xd2oxlebhs14:

Closure Types
~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_bsykgnbatpmi`
A :t:`closure type` is a unique anonymous :t:`function type` that encapsulates
all :t:`[capture target]s` of a :t:`closure expression`.

:dp:`fls_zfj4l8bigdg0`
A :t:`closure type` implements the :std:`core::ops::FnOnce` :t:`trait`.

:dp:`fls_bn0ueivujnqk`
A :t:`closure type` that does not move out its :t:`[capture target]s`
implements the :std:`core::ops::FnMut` :t:`trait`.

:dp:`fls_u01kt5glbuz8`
A :t:`closure type` that does not move out or mutate its :t:`[capture target]s`
implements the :std:`core::ops::Fn` :t:`trait`.

:dp:`fls_3jeootwe6ucu`
A :t:`closure type` that does not encapsulate :t:`[capture target]s` is
coercible to a :t:`function pointer type`.

:dp:`fls_63jqtyw0rz8c`
A :t:`closure type` implicitly implements the :std:`core::marker::Copy`
:t:`trait` if all the :t:`[type]s` of the :t:`[value]s` of the
:t:`capturing environment` implement the :std:`core::marker::Copy` :t:`trait`.

:dp:`fls_3c4g9njja5s5`
A :t:`closure type` implicitly implements the :std:`core::clone::Clone`
:t:`trait` if all the :t:`[type]s` of the :t:`[value]s` of the
:t:`capturing environment` implement the :std:`core::clone::Clone` :t:`trait`.

:dp:`fls_2nuhy0ujgq18`
A :t:`closure type` implicitly implements the :std:`core::marker::Send`
:t:`trait` if all the :t:`[type]s` of the :t:`[value]s` of the
:t:`capturing environment` implement the :std:`core::marker::Send` :t:`trait`.

:dp:`fls_5jh07heok8sy`
A :t:`closure type` implicitly implements the :std:`core::marker::Sync`
:t:`trait` if all the :t:`[type]s` of the :t:`[value]s` of the :t:`capturing
environment` implement the :std:`core::marker::Send` :t:`trait`.

.. _fls_airvr79xkcag:

Function Item Types
~~~~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_t24iojx7yc23`
A :t:`function item type` is a unique anonymous :t:`function type` that
identifies a :t:`function`.

:dp:`fls_sas3ahcshnrh`
An :t:`external function item type` is a :t:`function item type` where the related :t:`function` is an :t:`external block function`.

:dp:`fls_liwnzwu1el1i`
An :t:`unsafe function item type` is a :t:`function item type` where the related
:t:`function` is an :t:`unsafe function`.

:dp:`fls_e9x4f7qxvvjv`
A :t:`function item type` is coercible to a :t:`function pointer type`.

:dp:`fls_1941wid94hlg`
A :t:`function item type` implements the :std:`core::clone::Clone` :t:`trait`, the :std:`core::marker::Copy` :t:`trait`, the :std:`core::marker::Send` :t:`trait`, and the :std:`core::marker::Sync` :t:`trait`.

:dp:`fls_CSuxTkwR96j9`
A :t:`function item type` implements the :std:`core::ops::Fn` :t:`trait`, the :std:`core::ops::FnMut` :t:`trait`, the :std:`core::ops::FnOnce` :t:`trait`, unless the corresponding :t:`function`
- is an :t:`unsafe function`, or
- has :t:`attribute` :c:`target_feature`, or
- does not have a :t:`Rust ABI`.

.. _fls_3i4ou0dq64ny:

Pointer Types
-------------

.. rubric:: Legality Rules

:dp:`fls_3qI8FXMsyk0f`
A :t:`pointer type` is a :t:`type` whose :t:`[value]s` refer to memory locations.

.. _fls_ppd1xwve3tr7:

Raw Pointer Types
~~~~~~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   RawPointerTypeSpecification ::=
       $$*$$ ($$const$$ | $$mut$$) TypeSpecificationWithoutBounds

.. rubric:: Legality Rules

:dp:`fls_rpbhr0xukbx9`
A :t:`raw pointer type` is a :t:`pointer type` without safety and liveness guarantees.

:dp:`fls_8uWfFAsZeRCs`
An :t:`immutable raw pointer type` is a :t:`raw pointer type` subject to :t:`keyword` ``const``.

:dp:`fls_bYWfGDAQcWfA`
A :t:`mutable raw pointer type` is a :t:`raw pointer type` subject to :t:`keyword` ``mut``.

.. rubric:: Examples

.. code-block:: rust

   *const i128
   *mut bool

.. _fls_142vncdktbin:

Reference Types
~~~~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   ReferenceTypeSpecification ::=
       $$&$$ LifetimeIndication? $$mut$$? TypeSpecificationWithoutBounds

.. rubric:: Legality Rules

:dp:`fls_twhq24s8kchh`
A :t:`reference type` is a :t:`pointer type` with :t:`ownership`.

:dp:`fls_w4NbA7WhZfR2`
A :t:`shared reference type` is a :t:`reference type` not subject to :t:`keyword` ``mut``.

:dp:`fls_ie0avzljmxfm`
A :t:`shared reference type` prevents the direct mutation of a referenced :t:`value`.

:dp:`fls_15zdiqsm1q3p`
A :t:`shared reference type` implements the :std:`core::marker::Copy` :t:`trait`.

:dp:`fls_GUZuiST7ucib`
A :t:`mutable reference type` is a :t:`reference type` subject to :t:`keyword` ``mut``.

:dp:`fls_vaas9kns4zo6`
A :t:`mutable reference type` allows the direct mutation of a referenced :t:`value`.

:dp:`fls_n6ffcms5pr0r`
A :t:`mutable reference type` does not implement the :std:`copy::marker::Copy` :t:`trait`.

.. rubric:: Examples

.. code-block:: rust

   &i16
   &'a mut f32

.. _fls_xztr1kebz8bo:

Function Pointer Types
----------------------

.. rubric:: Syntax

.. syntax::

   FunctionPointerTypeSpecification ::=
       ForGenericParameterList? FunctionPointerTypeQualifierList $$fn$$
         $$($$ FunctionPointerTypeParameterList? $$)$$ ReturnTypeWithoutBounds?

   FunctionPointerTypeQualifierList ::=
       $$unsafe$$? AbiSpecification?

   FunctionPointerTypeParameterList ::=
       FunctionPointerTypeParameter ($$,$$ FunctionPointerTypeParameter)* $$,$$?

   FunctionPointerTypeParameter ::=
       OuterAttributeOrDoc* (FunctionPointerTypeParameterCore | VariadicPart | TypeSpecification)

   FunctionPointerTypeParameterCore ::=
       IdentifierOrUnderscore (TypeAscription | ($$:$$ VariadicPart))

.. rubric:: Legality Rules

:dp:`fls_v2wrytr3t04h`
A :t:`function pointer type` is a :t:`type` that refers to a :t:`function`.

:dp:`fls_5dd7icjcl3nt`
An :t:`unsafe function pointer type` is a function pointer type subject to :t:`keyword` ``unsafe``.

:dp:`fls_BbWdVLQPgopI`
A :t:`function pointer type` that specifies a :t:`variadic part` shall only use the :t:`[ABI]s` permitted on a :t:`variadic <variadic function>` :t:`external block function`.

:dp:`fls_g1iYVw7upBnH`
The :t:`return type` of a :t:`function pointer type` is determined as follows:

* :dp:`fls_8gpvNJfVlyaD`
  If the :t:`function pointer type` specifies a :s:`ReturnTypeWithoutBounds`, then the :t:`return type` is the specified :s:`ReturnTypeWithoutBounds`.

* :dp:`fls_KcI6yK0P8Onn`
  Otherwise the :t:`return type` is the :t:`unit type`.

.. rubric:: Undefined Behavior

:dp:`fls_52thmi9hnoks`
It is a :t:`validity invariant` for a :t:`value` of a :t:`function pointer type` to be not :c:`null`.

.. rubric:: Examples

.. code-block:: rust

   unsafe extern "C" fn (value: i32, ...) -> f64

.. _fls_1ompd93w7c9f:

Trait Types
-----------

.. _fls_3xqobbu7wfsf:

Impl Trait Types
~~~~~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   ImplTraitTypeSpecification ::=
       $$impl$$ UseCaptures? TypeBoundList

   ImplTraitTypeSpecificationOneBound ::=
       $$impl$$ UseCaptures? TraitBound

   UseCaptures ::=
       $$use$$ $$<$$ UseCapturesGenericArgs? $$>$$

   UseCapturesGenericArgs ::=
       UseCapturesGenericArg ($$,$$ UseCapturesGenericArg)* $$,$$?

   UseCapturesGenericArg ::=
       Identifier
     | Lifetime

.. rubric:: Legality Rules

:dp:`fls_a6zlvyxpgsew`
An :t:`impl trait type` is a :t:`type` that implements a :t:`trait`, where the
:t:`type` is known at compile time.

:dp:`fls_ieyqx5vzas2m`
An :t:`impl trait type` shall appear only within a :t:`function parameter` or
the :t:`return type` of a :t:`function`.

:dp:`fls_3aKZB0ILIkZw`
An :t:`anonymous return type` is an :t:`impl trait type` ascribed to a
:t:`function` :t:`return type`.

:dp:`fls_Xo1ODwOyX7Vm`
An :t:`anonymous return type` behaves as if it contains all declared :t:`[type
parameter]s` of the :t:`return type`'s :t:`function` and its parent :t:`trait`
or :t:`implementation`.

:dp:`fls_kTGFLFymTWch`
An :t:`anonymous return type` derived from an :t:`async function` behaves as if
it contains all declared :t:`[type parameter]s` and :t:`[lifetime parameter]s`
of the :t:`return type`'s :t:`function` and its parent :t:`trait` or
:t:`implementation`.

:dp:`fls_ECjhEI7eCwAj`
An :t:`impl trait type` shall not contain :t:`[opt-out trait bound]s`.

:dp:`fls_69hqMjvNno9u`
An :t:`use capture` is a :t:`generic parameter` referenced within an :t:`anonymous return type`.

:dp:`fls_KgH6c5cC4S0G`
An :t:`anonymous return type` that does not specify a list of :t:`[use capture]s` implicitly :t:`[use capture]s` all :t:`[type parameter]s` and :t:`[constant parameter]s` that are in :t:`scope`.

:dp:`fls_iT9WCNfUZQnC`
An :t:`anonymous return type` behaves as if it contains all its :t:`[use capture]s`.

.. rubric:: Examples

.. code-block:: rust

   fn anonymous_type_parameter
       (arg: impl Copy + Send + Sync) { ... }

   fn anonymous_return_type () -> impl MyTrait { ... }

.. _fls_qa98qdi42orq:

Trait Object Types
~~~~~~~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   TraitObjectTypeSpecification ::=
       $$dyn$$ TypeBoundList

   TraitObjectTypeSpecificationOneBound ::=
       $$dyn$$ TraitBound

.. rubric:: Legality Rules

:dp:`fls_sgrvona1nb6h`
A :t:`trait object type` is a :t:`type` that implements a :t:`trait`, where the
:t:`type` is not known at compile time.

:dp:`fls_eWac7zOda3lh`
The :t:`principal trait` of :t:`trait object type` is the first :t:`trait bound`.

:dp:`fls_9z8oleh0wdel`
The :t:`principal trait` shall denote an :t:`object safe` :t:`trait`.

:dp:`fls_hJII8XYAtZeY`
All non-:t:`principal trait` :t:`[trait bound]s` shall denote :t:`[auto trait]s`.

:dp:`fls_s0oy2c8t4yz9`
A :t:`trait object type` shall not contain :t:`[opt-out trait bound]s`.

:dp:`fls_CcoUug6b9ohU`
A :t:`trait object type` shall contain at most one :t:`lifetime bound`.

:dp:`fls_88b9bmhra55f`
A :t:`trait object type` is a :t:`dynamically sized type`. A
:t:`trait object type` permits late binding of :t:`[method]s`. A :t:`method`
invoked via a :t:`trait object type` involves dynamic dispatching.

.. rubric:: Examples

.. code-block:: rust

   dyn MyTrait
   dyn MyTrait + Send
   dyn MyTrait + 'static + Copy

.. _fls_3pbipk8ki18d:

Other Types
-----------

.. _fls_s45k21yn4qur:

Inferred Types
~~~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   InferredType ::=
       $$_$$

.. rubric:: Legality Rules

:dp:`fls_xdtgr5toulpb`
An :t:`inferred type` is a placeholder for a :t:`type` deduced by
:t:`type inference`.

:dp:`fls_3abhsuaa8nas`
An :t:`inferred type` shall not appear in the following positions:

* :dp:`fls_hBXlJhbhuoHY`
  Within the :s:`InitializationType` of a :s:`TypeAliasDeclaration`,

* :dp:`fls_Vxlr9ZcqiOvY`
  Within the :s:`ReturnType` of a :s:`FunctionDeclaration`,

* :dp:`fls_gE9VC8JXrl1N`
  Within the :s:`TypeAscription` of a :s:`ConstantDeclaration`, a :s:`ConstantParameter`, a :s:`FunctionParameterCore`, a :s:`RecordStructField`, a :s:`StaticDeclaration`, or a :s:`TypedSelf`,

* :dp:`fls_ybyQjFamI1Q5`
  Within the :s:`TypeSpecification` of a :s:`FunctionParameter`, an
  :s:`ImplementingType`, a :s:`TupleStructField`, a :s:`TypeBoundPredicate`, or
  a :s:`TypeParameter`.

:dp:`fls_9d8wbugmar1m`
An :t:`inferred type` forces a tool to deduce a :t:`type`, if possible.

.. rubric:: Examples

.. code-block:: rust

   let values: Vec<_> = (0 .. 10).collect();

.. _fls_XJCXBAJHzP3D:

Type Parameters
~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_dCIIVXGhXDlO`
A :t:`type parameter type` is a placeholder :t:`type` of a :t:`type parameter`
to be substituted by :t:`generic substitution`.

.. rubric:: Examples

.. code-block:: rust

   fn type_parameter<T>(parameter: T) {}

.. _fls_98lnexk53ru4:

Never Type
~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   NeverType ::=
       $$!$$

.. rubric:: Legality Rules

:dp:`fls_4u0v5uy95pyf`
The :t:`never type` is a :t:`type` that represents the result of a computation that never completes, also referred to as a :t:`diverging <diverging expression>` computation.

:dp:`fls_xmtc10qzw0ui`
The :t:`never type` has no :t:`[value]s`.

:dp:`fls_6w6fmu4wd05a`
The :t:`never type` is a :t:`zero-sized type` with :t:`alignment` one (see :p:`fls_bnq32vm1k8g7`).

:dp:`fls_ccuk81cdjang`
An :t:`expression` of the :t:`never type` can undergo :t:`type coercion` (see :p:`fls_sf0c3fbx8z57`) or :t:`never type adjustment` (see :p:`fls_uvyirsj39de6`) to any :t:`type`.

:dp:`fls_4k4pvxtp0o12`
The standard library :t:`type` :std:`core::convert::Infallible` is a :t:`type alias` for the :t:`never type`.

.. rubric:: Undefined Behavior

:dp:`fls_22e8quna7ed5`
It is :t:`validity invariant` to not have a :t:`value` of the :t:`never type`.

.. rubric:: Examples

:dp:`fls_orilen3jnh5z`
A diverging :t:`function`, an :t:`external block function`, a local :t:`binding`, and an :t:`underscore pattern` with :t:`[type ascription]s` of the :t:`never type`:

.. code-block:: rust

   pub fn diverges() -> ! {
       loop {}
   }

   unsafe extern "C" {
       pub safe fn no_return_extern_func() -> !;
   }

   pub fn local_never(flag: bool) {
       if flag {
           let _never_completes: ! = panic!();
       } else {
           let _: ! = loop {};
       }
   }

:dp:`fls_l5c2hvfw4t7j`
Using the :t:`never type` in a :t:`struct field`, as a :t:`generic argument`, and as an :t:`associated type` permitting irrefutable :t:`pattern` destructuring:

.. code-block:: rust

   use core::str::FromStr;

   pub struct Impossible {
       pub field: !,
   }

   pub fn always_ok() -> Result<u32, !> {
       Ok(42)
   }

   pub struct Anything(pub String);

   impl FromStr for Anything {
       type Err = !;

       fn from_str(s: &str) -> Result<Self, !> {
           Ok(Anything(s.to_owned()))
       }
   }

   pub fn parse_anything() -> Anything {
       // Does not need to check for `Err` because `FromStr::Err` is `!`.
       let Ok(s) = Anything::from_str("example");
       s
   }

.. _fls_olbj67eyxz2k:

Parenthesized Types
~~~~~~~~~~~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   ParenthesizedTypeSpecification ::=
       $$($$ TypeSpecification $$)$$

.. rubric:: Legality Rules

:dp:`fls_1dvo1epstrdv`
A :t:`parenthesized type` is a :t:`type` that disambiguates the interpretation
of :t:`[lexical element]s`.

.. rubric:: Examples

.. code-block:: rust

   &'a (dyn MyTrait + Send)

.. _fls_kgvleup5mdhq:

Type Aliases
------------

.. rubric:: Syntax

.. syntax::

   TypeAliasDeclaration ::=
       $$type$$ Name GenericParameterList? ($$:$$ TypeBoundList)? WhereClause?
         ($$=$$ InitializationType WhereClause?)? $$;$$

   InitializationType ::=
       TypeSpecification

.. rubric:: Legality Rules

:dp:`fls_bibigic4jjad`
A :t:`type alias` is an :t:`item` that defines a :t:`name` for a :t:`type`.

:dp:`fls_rosdkeck5ax2`
A :t:`type alias` shall not have a :s:`TypeBoundList` unless it is an
:t:`associated item`.

:dp:`fls_drxl7u3etfp9`
The last :t:`where clause` is rejected, but may still be consumed by
:t:`[macro]s`.

.. rubric:: Examples

.. code-block:: rust

   type Point = (f64, f64);

.. _fls_7pby13muw48o:

Representation
--------------

.. _fls_g1z6bpyjqxkz:

Type Layout
~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_kdbq02iguzgl`
All :t:`[value]s` have an :t:`alignment` and a :t:`size`.

:dp:`fls_Im7miUSS87xs`
A :t:`fixed sized type` is a :t:`type` that implements the :std:`core::marker::Sized` :t:`trait`.

:dp:`fls_aQgOFrzAhdsC`
A :t:`thin pointer type` is a :t:`pointer type` that refers to a :t:`fixed sized type`.

:dp:`fls_26Xgem831Nqg`
A :t:`dynamically sized type` is a :t:`type` that does not implement the :std:`core::marker::Sized` :t:`trait`.

:dp:`fls_ozYgHEHFTT5c`
A :t:`fat pointer type` is a :t:`pointer type` whose contained :t:`type specification` is a :t:`dynamically sized type`.

:dp:`fls_muxfn9soi47l`
The :t:`alignment` of a :t:`value` specifies which addresses are valid for
storing the :t:`value`. :t:`Alignment` is measured in bytes, is at least one,
and always a power of two. A :t:`value` of :t:`alignment` ``N`` is stored at an
address that is a multiple of ``N``.

:dp:`fls_1pbwigq6f3ha`
The :t:`size` of a :t:`type` is the offset in bytes between successive elements
in :t:`array type` ``[T, N]`` where ``T`` is the :t:`type` of the :t:`value`,
including any padding for :t:`alignment`. :t:`Size` is a multiple of the
:t:`alignment`.

:dp:`fls_bk3nm2n47afu`
The :t:`size` of :t:`[scalar type]s` is as follows:

.. list-table::

   * - :dp:`fls_z3i758jshvhx`
     - **Type**
     - **Size**
   * - :dp:`fls_uixe1ruv52be`
     - :c:`bool`
     - 1
   * - :dp:`fls_7at60xlxm9u4`
     - :c:`u8`, :c:`i8`
     - 1
   * - :dp:`fls_395247pkxv48`
     - :c:`u16`, :c:`i16`
     - 2
   * - :dp:`fls_tbe9sc75timc`
     - :c:`u32`, :c:`i32`
     - 4
   * - :dp:`fls_7jaqx33re3hg`
     - :c:`u64`, :c:`i64`
     - 8
   * - :dp:`fls_asys0iz6m0md`
     - :c:`u128`, :c:`i128`
     - 16
   * - :dp:`fls_wfv5vcxl2lc7`
     - :c:`f32`
     - 4
   * - :dp:`fls_x8dfw50z9c`
     - :c:`f64`
     - 8
   * - :dp:`fls_nyxnnlwmt5gu`
     - :c:`char`
     - 4

:dp:`fls_lwmrljw9m0pb`
Types :c:`usize` and :c:`isize` have :t:`size` big enough to contain every
address on the target platform.

:dp:`fls_pzi6izljfv0f`
For :t:`type` :c:`str`, the :t:`layout` is that of :t:`slice type`
``[u8]``.

:dp:`fls_7cjbxleo998q`
For :t:`array type` ``[T; N]`` where ``T`` is the :t:`element type` and ``N``
is :t:`size operand`, the :t:`alignment` is that of ``T``, and the :t:`size` is
calculated as ``core::mem::size_of::<T>() * N``.

:dp:`fls_veotnstzigw2`
For a :t:`slice type`, the :t:`layout` is that of the :t:`array type` it slices.

:dp:`fls_nmoqk7jo1kzf`
For a :t:`tuple type`, the :t:`layout` is tool-defined. For a :t:`unit tuple`,
the :t:`size` is zero and the :t:`alignment` is one.

:dp:`fls_bnq32vm1k8g7`
For the :t:`never type`, the :t:`size` is zero and the :t:`alignment` is one.

:dp:`fls_gd7wozpn2ecp`
For a :t:`closure type`, the :t:`layout` is tool-defined.

:dp:`fls_18ke90udyp67`
For a :t:`thin pointer`, the :t:`size` and :t:`alignment` are those of :t:`type` :c:`usize`.

:dp:`fls_nrqG8i3fmpm4`
For a :t:`function pointer type`, the :t:`size` and :t:`alignment` are those of a :t:`thin pointer`.

:dp:`fls_e5hivr6m5s3h`
For a :t:`fat pointer type`, the :t:`size` and :t:`alignment` are tool-defined, but are at least those of a :t:`thin pointer`.
For a :t:`fat pointer type` whose contained :t:`type` is that of a :t:`slice` or :t:`trait object type` the :t:`size` is that of two times the size of :t:`type` :c:`usize` and the :t:`alignment` is that of :t:`type` :c:`usize`.

:dp:`fls_hlbsjggfxnt2`
For a :t:`trait object type`, the :t:`layout` is the same as the :t:`value`
being coerced into the :t:`trait object type` at runtime.

:dp:`fls_sdrb0k2r18my`
For a :t:`struct type`, the memory layout is undefined, unless the
:t:`struct type` is subject to :t:`attribute` :c:`repr`.

:dp:`fls_gt3tkbn4bsa6`
For a :t:`union type`, the memory layout is undefined, unless the
:t:`union type` is subject to :t:`attribute` :c:`repr`. All :t:`[union field]s`
share a common storage.

:dp:`fls_njvdevz0xqc0`
The :t:`size` of a :t:`recursive type` shall be finite.

.. _fls_ohhsmifo0urd:

Type Representation
~~~~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_mpqlyi3lgrfv`
:t:`Type representation` specifies the :t:`layout` of :t:`[field]s` of
:t:`[abstract data type]s`. :t:`Type representation` changes the bit padding
between :t:`[field]s` of :t:`[abstract data type]s` as well as their order, but
does not change the :t:`layout` of the :t:`[field]s` themselves.

:dp:`fls_9dhnanv21y9z`
:t:`Type representation` is classified into:

* :dp:`fls_3dwtkr7vzha0`
  :t:`C representation`,

* :dp:`fls_q465p1xuzxi`
  :t:`Default representation`,

* :dp:`fls_hrsdn21jmgx2`
  :t:`Primitive representation`,

* :dp:`fls_ergdb18tpx25`
  :t:`Transparent representation`.

:dp:`fls_8s1vddh8vdhy`
:t:`C representation` lays out a :t:`type` such that the :t:`type` is
interoperable with the :t:`C` language.

:dp:`fls_b005bktrkrxy`
:t:`Default representation` makes no guarantees about the :t:`layout`.

:dp:`fls_7plbkqlmed0r`
:t:`Primitive representation` is the :t:`type representation` of individual
:t:`[integer type]s`. :t:`Primitive representation` applies only to an
:t:`enum type` that is not a :t:`zero-variant enum type`. It is possible to
combine :t:`C representation` and :t:`primitive representation`.

:dp:`fls_ml4khttq3w5k`
:t:`Transparent representation` applies only to an :t:`enum type` with a single :t:`enum variant` or a :t:`struct type` where the :t:`struct type` or :t:`enum variant` has any number of :t:`[field]s` whose :t:`[type]s` are determined at definition time to be :t:`[fixed sized type]s` of :t:`size` zero and :t:`alignment` one on all targets (permitting concrete :t:`[zero-sized type]s` of :t:`alignment` one, fixed-length zero-sized :t:`[array type]s` of :t:`alignment` one, :std:`core::marker::PhantomData` and non-:t:`C representation` wrappers around it, and :t:`[associated type]s` normalized at definition time to such :t:`[type]s`, while excluding :t:`[type]s` containing unnormalized :t:`[generic parameter]s` whose :t:`layout` cannot be determined at definition time, :t:`[array type]s` with unevaluated :t:`[constant parameter]s` in their lengths, :t:`[type]s` structurally containing a :t:`C representation` :t:`type` regardless of its :t:`size` other than as a :t:`type argument` to :std:`core::marker::PhantomData`, and :t:`[type]s` structurally containing a :t:`type` defined in another :t:`crate` that has a non-public :t:`field` or whose definition or an :t:`enum variant` thereof is subject to :t:`attribute` :c:`non_exhaustive`, other than as a :t:`type argument` to :std:`core::marker::PhantomData` or through standard library :t:`transparent representation` wrappers such as :std:`core::mem::ManuallyDrop`, :std:`core::mem::MaybeUninit`, :std:`core::cell::UnsafeCell`, and :std:`core::cell::Cell`, whose wrapped :t:`type` is checked instead), and at most one other :t:`field`.

:dp:`fls_9q2iqzbup8oy`
:t:`[Type]s` subject to :t:`transparent representation` have the same :t:`layout` and :t:`ABI` as that single other :t:`field`, if present, or have :t:`size` zero and :t:`alignment` one (the :t:`layout` and :t:`ABI` of the :t:`unit type`) otherwise. A :t:`type` subject to :t:`transparent representation` retains the :t:`[validity invariant]s` of all of its :t:`[field]s` (in particular, a :t:`field` of the :t:`never type` still renders the :t:`type` uninhabited).

:dp:`fls_fsbf6ist38ix`
:t:`Type representation` may be specified using :t:`attribute` :c:`repr`. An
:t:`enum type`, a :t:`struct type`, or a :t:`union type` that is not subject to
:t:`attribute` :c:`repr` has :t:`default representation`.

:dp:`fls_qkkc8x2oghst`
:t:`Type representation` may be specified using :t:`attribute` :c:`[repr]` and
modified further using :t:`attribute` :c:`[repr]`'s :s:`Alignment`
:t:`[representation modifier]s`. A :t:`representation modifier` shall apply only
to a :t:`struct type` or a :t:`union type` subject to :t:`C representation` or
:t:`default representation`.

.. _fls_xc1hof4qbf6p:

Enum Type Representation
^^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_p0c62ejo1u1t`
:t:`[Zero-variant enum type]s` shall not be subject to :t:`C representation`.

:dp:`fls_efp1kfgkpba8`
The :t:`size` and :t:`alignment` of an :t:`enum type` without :t:`[field]s`
subject to :t:`C representation`, :t:`default representation`, or
:t:`primitive representation` are those of its :t:`discriminant`.

:dp:`fls_s9c0a0lg6c0p`
The :t:`discriminant type` of an :t:`enum type` with :t:`C representation` is
the corresponding :t:`c signed int type` for the target platform's :t:`C`
:t:`ABI`.

:dp:`fls_slhvf3gmqz4h`
The :t:`discriminant type` of an :t:`enum type` with :t:`default representation`
is tool-defined.

:dp:`fls_u1zy06510m56`
The :t:`discriminant type` of an :t:`enum type` with
:t:`primitive representation` is the :t:`integer type` specified by the
:t:`primitive representation`.

:dp:`fls_ryvqkcx48u74`
It is a static error if the :t:`discriminant type` cannot hold all the
:t:`discriminant` :t:`[value]s` of an :t:`enum type`.

:dp:`fls_zhle0rb0vhpc`
An :t:`enum type` subject to :t:`transparent representation` shall have a single :t:`enum variant` whose :t:`[field]s` consist of:

* :dp:`fls_45f57s1gmmh5`
  at most one :t:`field` whose :t:`type` is not both determined at definition time to be a :t:`fixed sized type` of :t:`size` zero and :t:`alignment` one on all targets and permitted without exclusion under :p:`fls_ml4khttq3w5k`, and

* :dp:`fls_hz012yus6b4g`
  any number of :t:`[field]s` whose :t:`[type]s` are both determined at definition time to be :t:`[fixed sized type]s` of :t:`size` zero and :t:`alignment` one on all targets and permitted without exclusion under :p:`fls_ml4khttq3w5k`.

:dp:`fls_q5akku2idrwh`
An :t:`enum type` subject to :t:`C representation` or :t:`primitive
representation` has the same :t:`type representation` as a :t:`union type` with
:t:`C representation` that is laid out as follows:

* :dp:`fls_r6o1wv76yw6m`
  Each :t:`enum variant` corresponds to a :t:`struct` whose :t:`struct type` is
  subject to :t:`C representation` and laid out as follows:

  * :dp:`fls_3k1tcfxp0g63`
    The :t:`type` of the first :t:`field` of the :t:`struct type` is the
    :t:`discriminant type` of the :t:`enum type`.

  * :dp:`fls_ebs77rxvk9st`
    The remaining :t:`[field]s` of the :t:`struct type` are the :t:`[field]s` of
    the :t:`enum variant`, in the same declarative order.

:dp:`fls_k907i6w83s2`
An :t:`enum type` subject to :t:`transparent representation` has the same :t:`layout` and :t:`ABI` as that single other :t:`field` of its :t:`enum variant` if one is present, otherwise the :t:`enum type` has :t:`size` zero and :t:`alignment` one (the :t:`layout` and :t:`ABI` of the :t:`unit type`), while retaining the :t:`[validity invariant]s` of all :t:`[field]s` of its :t:`enum variant` (see :p:`fls_ml4khttq3w5k` and :p:`fls_9q2iqzbup8oy`).

.. _fls_rjxpof29a3nl:

Struct Type Representation
^^^^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_jr9dykj6rydn`
The :t:`alignment` of a :t:`struct type` subject to :t:`C representation` is
the :t:`alignment` of the most-aligned :t:`field` in it.

:dp:`fls_6ck71twmnbg5`
The :t:`size` of a :t:`struct type` subject to :t:`C representation` is
determined as follows:

#. :dp:`fls_hydq3pvm00bn`
   Initialize a current offset to zero.

#. :dp:`fls_yzcdffahxcz`
   For each :t:`field` of the :t:`struct type` in declarative order:

   #. :dp:`fls_t2yqmphfd6he`
      Calculate the :t:`size` and :t:`alignment` of the :t:`field`.

   #. :dp:`fls_fa5nkvu07jlp`
      If the current offset is not a multiple of the :t:`[field]'s`
      :t:`alignment`, add byte padding to the current offset until it is a
      multiple of the :t:`alignment`. The offset of the :t:`field` is the
      current offset.

   #. :dp:`fls_x2pkmgbp63xx`
      Increase the current offset by the :t:`size` of the :t:`field`.

   #. :dp:`fls_y6dwc1ndm395`
      Proceed with the next :t:`field`.

#. :dp:`fls_2npku94ookdn`
   Round up the current offset to the nearest multiple of the :t:`[struct
   type]'s` :t:`alignment`.

#. :dp:`fls_h7nvs25rsi0y`
   The :t:`size` of the :t:`struct type` is the current offset.

:dp:`fls_iu93vpyihrpj`
A :t:`struct type` subject to :t:`transparent representation` shall have :t:`[field]s` consisting of:

* :dp:`fls_7sjkej5otxo`
  At most one :t:`field` whose :t:`type` is not both determined at definition time to be a :t:`fixed sized type` of :t:`size` zero and :t:`alignment` one on all targets and permitted without exclusion under :p:`fls_ml4khttq3w5k`, and

* :dp:`fls_gwhceoy0m3or`
  Any number of :t:`[field]s` whose :t:`[type]s` are both determined at definition time to be :t:`[fixed sized type]s` of :t:`size` zero and :t:`alignment` one on all targets and permitted without exclusion under :p:`fls_ml4khttq3w5k`.

:dp:`fls_hvkalvr4e2v0`
A :t:`struct type` subject to :t:`transparent representation` has the same :t:`layout` and :t:`ABI` as that single other :t:`field` if one is present, otherwise the :t:`struct type` has :t:`size` zero and :t:`alignment` one (the :t:`layout` and :t:`ABI` of the :t:`unit type`), while retaining the :t:`[validity invariant]s` of all of its :t:`[field]s` (see :p:`fls_ml4khttq3w5k` and :p:`fls_9q2iqzbup8oy`).

.. _fls_cmq8ogs84ivh:

Union Type Representation
^^^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_opz1p1neldsg`
The :t:`size` of a :t:`union type` subject to :t:`C representation` is
the maximum of the :t:`[size]s` of all its :t:`[field]s`, rounded up to
:t:`alignment` of the :t:`union type`.

:dp:`fls_y5qtvbx5m90g`
The :t:`alignment` of a :t:`union type` subject to :t:`C representation` is the
maximum of the :t:`[alignment]s` of all of its :t:`[field]s`.

.. _fls_j02707n615z0:

Type Model
----------

.. _fls_3gapgqys3ceb:

Recursive Types
~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_z22std1crl49`
A :t:`recursive type` is a :t:`type` whose contained :t:`[type]s` refer back to
the containing :t:`type`, either directly or by referring to another :t:`type`
which refers back to the original :t:`recursive type`.

:dp:`fls_eddnwlr0rz59`
A :t:`type` that is not an :t:`abstract data type` shall not be recursive.

.. rubric:: Examples

.. code-block:: rust

   enum List<T> {
       Nil,
       Cons(T, Box<List<T>>)
   }

.. _fls_exe4zodlwfez:

Type Unification
~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_ryvdhkgm7vzj`
:t:`Type unification` is the process by which :t:`type inference` propagates
known :t:`[type]s` across the :t:`type inference root` and assigns concrete
:t:`[type]s` to :t:`[type variable]s`, as well as a general mechanism to check
for compatibility between two :t:`[type]s` during :t:`method resolution`.

:dp:`fls_67VZrx6dw68H`
A :t:`type` is said to :t:`unify` with another :t:`type` when the domains,
ranges, and structures of both :t:`[type]s` are compatible according to the
rules detailed below.

:dp:`fls_aie0tr62vhw5`
Two types that :t:`unify` are said to be :t:`[unifiable type]s`.

:dp:`fls_3U7Ue6Xzuv9M`
:t:`Type unification` is a symmetric operation. If :t:`type` ``A`` unifies
with :t:`type` ``B``, then ``B`` also unifies with ``A`` and such
:t:`type unification` results in the same observable effects.

:dp:`fls_tIiw5WkTRNf7`
If one of the two :t:`[type]s` is a :t:`type variable`, :t:`type unification`
proceeds as follows:

#. :dp:`fls_EoEbldkKBQW0`
   If either :t:`type` is a :t:`global type variable`, the :t:`global type variable` is assigned the :t:`type` of the other unification operand. In particular, when a :t:`global type variable` is unified with a :t:`diverging type variable`, the :t:`global type variable` is assigned the :t:`diverging type variable`, so the unified representative remains a :t:`diverging type variable`.

#. :dp:`fls_16ZDp8PaKi5P`
   Otherwise, if either :t:`type` is a :t:`diverging type variable`, the :t:`diverging type variable` is assigned the :t:`type` of the other unification operand. When a :t:`diverging type variable` is unified with another :t:`diverging type variable`, the unified representative remains a :t:`diverging type variable`; when it is assigned a non-variable :t:`type`, an :t:`integer type variable`, or a :t:`floating-point type variable`, it is no longer a :t:`diverging type variable`, and any :t:`[global type variable]s` contained within an assigned compound :t:`type` do not become :t:`[diverging type variable]s`.

#. :dp:`fls_pGRLTACDvzv2`
   Otherwise, if one :t:`type` ``T`` is an :t:`integer type variable`, behavior
   depends on the other :t:`type` ``U``:

   #. :dp:`fls_fTy3FVt0fK9g`
      If ``U`` is an :t:`integer type` or an :t:`integer type variable`, the
      :t:`integer type variable` ``T`` is assigned :t:`type` ``U``.

   #. :dp:`fls_7IsrfUoPXSZU`
      Otherwise, :t:`type unification` fails.

#. :dp:`fls_Hb95CPyUpCmc`
   Otherwise, if one :t:`type` ``T`` is a :t:`floating-point type variable`,
   behavior depends on the other :t:`type` ``U``:

   #. :dp:`fls_jEZVWlfVPevb`
      If ``U`` is a :t:`floating-point type` or an
      :t:`floating-point type variable`, the :t:`floating-point type variable`
      ``T`` is assigned :t:`type` ``U``.

   #. :dp:`fls_nKcqFo7yIDBe`
      Otherwise, :t:`type unification` fails.

#. :dp:`fls_jkaiBnApJAtt`
   Otherwise, neither :t:`type` is a :t:`type variable`, and the rules below
   are in effect.

:dp:`fls_dhksyjrvx9a`
A :t:`scalar type` is unifiable only with itself.

:dp:`fls_hf0cfkrmt655`
The :t:`never type` is unifiable only with itself.

:dp:`fls_k9dag68qpe93`
An :t:`array type` is unifiable only with another :t:`array type` when

* :dp:`fls_m6d9qj9q9u1i`
  The :t:`[element type]s` of both :t:`[array type]s` are unifiable, and

* :dp:`fls_gg3x25qvymmq`
  The sizes of both :t:`[array type]s` are the same.

:dp:`fls_ni296ev8x9v9`
A :t:`slice type` is unifiable only with another :t:`slice type` when the
:t:`[element type]s` of both :t:`[slice type]s` are unifiable.

:dp:`fls_i1m41c4wkfc0`
:t:`Type` :c:`str` is unifiable only with itself.

:dp:`fls_mpq64eal9jo3`
A :t:`tuple type` is unifiable only with another :t:`tuple type` when:

* :dp:`fls_kcr8npsmy0e5`
  The :t:`arity` of both :t:`[tuple type]s` is the same, and

* :dp:`fls_kq3lv1zbangz`
  The :t:`[type]s` of the corresponding :t:`[tuple field]s` are unifiable.

:dp:`fls_so2cgqmawlm7`
An :t:`abstract data type` is unifiable only with another
:t:`abstract data type` when:

* :dp:`fls_vsax8w6y794m`
  The two :t:`[abstract data type]s` are the same :t:`type`, and

* :dp:`fls_1j1wc3uxs7h6`
  The corresponding :t:`[generic substitution]s` are unifiable.

:dp:`fls_9dpea9ty0c2l`
A :t:`closure type` is unifiable only with another :t:`closure type` when:

* :dp:`fls_42oj1ekjihq1`
  The two :t:`[closure type]s` are the same closure, and

* :dp:`fls_gebpqqqvvklf`
  The corresponding :t:`[generic substitution]s` are unifiable.

:dp:`fls_i221hm7rssik`
A :t:`function item type` is unifiable only with another :t:`function item type`
when:

* :dp:`fls_74cug5zfv2wv`
  The two :t:`[function item type]s` are the same function, and

* :dp:`fls_keezxl8v4snf`
  The corresponding :t:`[generic substitution]s` are unifiable.

:dp:`fls_wz2etmkpvxed`
A :t:`function pointer type` is unifiable only with another
:t:`function pointer type` when:

* :dp:`fls_rmqcbb5ja4va`
  The :t:`[lifetime]s` are :t:`variance`-conformant, and

* :dp:`fls_uu8je75y5pss`
  The :t:`unsafety` is the same, and

* :dp:`fls_oksjiq3nmq2k`
  The :t:`ABI` is the same, and

* :dp:`fls_52ymp79ert2`
  The number of :t:`[function parameter]s` is the same, and

* :dp:`fls_g2u1dfhphrrg`
  The :t:`[type]s` of the corresponding :t:`[function parameter]s` are
  unifiable, and

* :dp:`fls_2xgq66qp3h95`
  The presence of a :t:`variadic part` is the same, and

* :dp:`fls_5dh8c5gg0hmk`
  The :t:`[return type]s` are unifiable.

:dp:`fls_ismr7wwvek4q`
A :t:`raw pointer type` is unifiable only with another :t:`raw pointer type`
when:

* :dp:`fls_x9933rjecrna`
  The :t:`mutability` is the same, and

* :dp:`fls_mizmcykgdisb`
  The :t:`[target type]s` are unifiable.

:dp:`fls_paoh0wttde2z`
A :t:`reference type` is unifiable only with another :t:`reference type` when:

* :dp:`fls_akko4dmp4nkw`
  The :t:`mutability` is the same, and

* :dp:`fls_8gldjjxbyyb4`
  The :t:`[target type]s` are unifiable.

:dp:`fls_8jad1ztcuxha`
An :t:`anonymous return type` is unifiable with another :t:`type` when:

* :dp:`fls_j3w9ap9zaqud`
  The :t:`[lifetime]s` are :t:`variance`-conformant, and

* :dp:`fls_yvllot5qnc4s`
  The other :t:`type` implements all :t:`[trait]s` specified by the
  :t:`anonymous return type`.

:dp:`fls_hza5n5eb18ta`
An :t:`impl trait type` is unifiable only with itself.

:dp:`fls_ww16urcjrj6i`
A :t:`trait object type` is unifiable only with another :t:`trait object type`
when:

* :dp:`fls_bnp6or49voxp`
  The :t:`[bound]s` are unifiable, and

* :dp:`fls_hdo4c849q3lo`
  The :t:`[lifetime]s` are unifiable.

:dp:`fls_w9dx5h7m31sj`
A :t:`type alias` is unifiable with another :t:`type` when the aliased :t:`type`
is unifiable with the other :t:`type`.

.. _fls_dw33yt5g6m0k:

Type Coercion
~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_w5pjcj9qmgbv`
:t:`Type coercion` is an implicit operation that changes the :t:`type` of a :t:`value`. Any implicit conversion allowed by :t:`type coercion` to a :t:`fixed sized type` can be made explicit using a :t:`type cast expression` (see :p:`fls_3ww5gbk9w4ys`).

:dp:`fls_5v0n2a32bk95`
A :t:`type coercion` takes place at a :t:`coercion site` or within a
:t:`coercion-propagating expression`.

:dp:`fls_j3kbaf43sgpj`
The following :t:`[construct]s` constitute a :dt:`coercion site`:

* :dp:`fls_wxrugvlazy6v`
  The :t:`[argument operand]s` of a :t:`call expression` or a
  :t:`method call expression`.

* :dp:`fls_85leyki1sj76`
  The :t:`right operand` of an :t:`arithmetic expression`, :t:`bit expression`, or :t:`comparison expression`, and the :t:`modifying operand` of a :t:`compound assignment expression`.

* :dp:`fls_lvy8y0yywyh0`
  The :t:`operand` of a :t:`base initializer`.

* :dp:`fls_qyetqsavkitq`
  The :t:`value operand` of a :t:`basic assignment` whose :t:`assignee operand` is a :t:`place expression` (including a :t:`parenthesized expression` wrapping a :t:`place expression`, and excluding an :t:`underscore expression` or a :t:`parenthesized expression` wrapping an :t:`underscore expression` or a destructuring assignee; see :p:`fls_SZmiJjI43fQL`).

* :dp:`fls_bhzmble1itog`
  The :t:`expression` of a :t:`constant argument`, :t:`constant initializer`, :t:`constant parameter initializer`, :t:`discriminant initializer`, or :t:`size operand` of an :t:`array expression` or :t:`array type`.

* :dp:`fls_eu4bt3dw1b8c`
  A :t:`field` of an :t:`abstract data type`.

* :dp:`fls_apstt4elv2k7`
  A :t:`function` or :t:`closure expression` result (including the :t:`operand` of a :t:`return expression`).

* :dp:`fls_czw9s607yngw`
  The :t:`indexing operand` of an :t:`index expression` (after inferring that :t:`indexing operand` without a contextual :t:`expected type`; see :p:`fls_t0mitje0id9c`).

* :dp:`fls_sp794uzfiofr`
  A :t:`let statement` with an explicit :t:`type specification` whose :t:`pattern` does not contain a :t:`reference identifier pattern` (including a :t:`shorthand deconstructor` with :t:`keyword` ``ref``, see :p:`fls_8364ueejn5y3`).

* :dp:`fls_qatxsa2qotnc`
  Each present :t:`operand` of a :t:`range expression`.

* :dp:`fls_xfqny6bwzsu9`
  A :t:`static` declaration.

:dp:`fls_u0e42y7nvn7e`
The following :t:`[expression]s` constitute a
:dt:`coercion-propagating expression`:

* :dp:`fls_p8hp5y506nam`
  Each :t:`operand` of an :t:`array expression`.

* :dp:`fls_fjc9xev8rcu6`
  The :t:`tail expression` of a :t:`block expression`.

* :dp:`fls_n1kh3z8d4q8y`
  The :t:`operand` of a :t:`parenthesized expression`, when that :t:`parenthesized expression` is itself permitted to undergo :t:`type coercion` (inheriting any enclosing restrictions from :p:`fls_sp794uzfiofr` and :p:`fls_wc1qtfvfekks`).

* :dp:`fls_dgoypa3hcxc0`
  Each :t:`operand` of a :t:`tuple expression`.

:dp:`fls_h8dkehit8rza`
:t:`Type coercion` from a source :t:`type` to a target :t:`type` is allowed to
occur when:

* :dp:`fls_z00wtlna6grk`
  The source :t:`type` is a :t:`subtype` of the target :t:`type`.

* :dp:`fls_rfjdh79k0wou`
  The source :t:`type` ``T`` coerces to intermediate :t:`type` ``W``, and
  intermediate :t:`type` ``W`` coerces to target :t:`type` ``U``.

* :dp:`fls_e3lgrtqb7jwe`
  The source :t:`type` is ``&T`` and the target :t:`type` is ``*const T``.

* :dp:`fls_fwy2z11c1sji`
  The source :t:`type` is ``&T`` and the target :t:`type` is ``&U``, where ``T``
  implements the ``core::ops::Deref<Target = U>`` :t:`trait`.

* :dp:`fls_aujb44849tq1`
  The source :t:`type` is ``&mut T`` and the target :t:`type` is ``&T``.

* :dp:`fls_p3ym3ycrnd5m`
  The source :t:`type` is ``&mut T`` and the target :t:`type` is ``*mut T``.

* :dp:`fls_jmo42qgix5uw`
  The source :t:`type` is ``&mut T`` and the target :t:`type` is ``&U``, where
  ``T`` implements the ``core::ops::Deref<Target = U>`` :t:`trait`.

* :dp:`fls_tbt4236igdzb`
  The source :t:`type` is ``&mut T`` and the target :t:`type` is ``&mut U``,
  where ``T`` implements the ``core::ops::DerefMut<Target = U>`` :t:`trait`.

* :dp:`fls_7ri4jk2dydfn`
  The source :t:`type` is ``*mut T`` and the target :t:`type` is ``*const T``.

* :dp:`fls_6r3kn0nk5b8o`
  The source :t:`type` is ``type_constructor(T)`` and the target :t:`type` is
  ``type_constructor(U)``, where ``type_constructor`` is one of ``&W``,
  ``&mut W``, ``*const W``, or ``*mut W``, and ``U`` can be obtained from ``T``
  using :t:`unsized coercion`.

* :dp:`fls_ulcdetwp6x96`
  The source :t:`type` is a :t:`function item type`, the target :t:`type` is
  a :t:`function pointer type` and the source's :t:`function signature` is a :t:`subtype` of the target's :t:`function signature`.

* :dp:`fls_2uv1r0gni1fk`
  The source :t:`type` is a non-capturing :t:`closure type` other than an :t:`async closure type`, the target :t:`type` is a :t:`function pointer type`, and the source's :t:`function signature` is a :t:`subtype` of the target's :t:`function signature`.

* :dp:`fls_sf0c3fbx8z57`
  The source :t:`type` is the :t:`never type` and the target :t:`type` is any :t:`type`, provided the coerced :t:`expression` is read as specified in :p:`fls_wc1qtfvfekks`.

* :dp:`fls_SYnFJBhi0IWj`
  The source :t:`type` is a :t:`trait object type` and the target :t:`type` is a :t:`trait object type` with the same or no :t:`principal trait`, and the target :t:`type` has the same or less non-:t:`principal trait` :t:`[trait bound]s`.

* :dp:`fls_QB4c6FNKxaPl`
  The source :t:`type` is a :t:`trait object type` with some :t:`principal trait` ``T``
  and the target :t:`type` is a :t:`trait object type` with some :t:`principal trait` ``U``,
  where ``U`` is a :t:`supertrait` of ``T``.

:dp:`fls_iiiu2q7pym4p`
An :t:`unsized coercion` is a :t:`type coercion` that converts a :t:`sized type`
into an :t:`unsized type`. :t:`Unsized coercion` from a source :t:`type` to a
target :t:`type` is allowed to occur when:

* :dp:`fls_jte6n2js32af`
  The source :t:`type` is :t:`array type` ``[T; N]`` and the target :t:`type` is
  :t:`slice type` ``[T]``.

* :dp:`fls_20pvqqayzqra`
  The source :t:`type` is ``T`` and the target :t:`type` is ``dyn U``, where
  ``T`` implements ``U + core::marker::Sized``, and ``U`` is :t:`object safe`.

* :dp:`fls_j8rcy0xvd155`
  The source type is

.. code-block:: rust

               S<..., T, ...> {
                   ...
                   last_field: X
               }

:dp:`fls_wuka4uyo3oj7`
where

* :dp:`fls_w15yo8yvuxq3`
  ``S`` is a :t:`struct type`,

* :dp:`fls_7aw3ifbvfgbd`
  ``T`` implements ``core::marker::Unsize<U>``,

* :dp:`fls_cnkth59djwgl`
  ``last_field`` is a :t:`struct field` of ``S``,

* :dp:`fls_4wbk7pqj010i`
  The :t:`type` of ``last_field`` involves ``T`` and if the :t:`type` of
  ``last_field`` is ``W<T>``, then ``W<T>`` implements
  ``core::marker::Unsize<W<U>>``,

* :dp:`fls_47u0039t0l8f`
  ``T`` is not part of any other :t:`struct field` of ``S``.

:dp:`fls_bmh6g3jju7eq`
and the target ``type`` is ``S<..., U, ...>``.

:dp:`fls_da4w32rsrwxc`
:dt:`Least upper bound coercion` is a :t:`multi-[type coercion]` that is used for an :t:`error propagation expression` (see :p:`fls_r4pr2joa4z70`) and in the following scenarios:

* :dp:`fls_zi5311z1w7re`
  To find the common :t:`type` of multiple :t:`if expression` branches.

* :dp:`fls_zst5pa29rpt`
  To find the common :t:`type` of multiple :t:`if let expression` branches.

* :dp:`fls_agw1aej616vf`
  To find the common :t:`type` for multiple :t:`match expression`
  :t:`[match arm]s`.

* :dp:`fls_tnbga5dl4gz8`
  To find the common :t:`type` of :t:`array expression` :t:`[operand]s`.

* :dp:`fls_lm0dR3xRvlbx`
  To find the common :t:`type` of the :t:`[break type]s` of all :t:`[break expression]s` associated with an :t:`infinite loop expression`.

* :dp:`fls_KBc4CJTyytUZ`
  To find the common :t:`type` of the :t:`tail expression` :t:`type` and the :t:`[break type]s` of all :t:`[break expression]s` associated with an :t:`labeled block expression`.

* :dp:`fls_yoreux8tn65x`
  To check compatibility of the :t:`[return expression]s` (each using its :t:`operand`, or the :t:`unit type` if omitted) and :t:`closure body` of a :t:`closure expression` sequentially in program order without widening or replacing an already constrained target :t:`type`: against the closure's deduced, declared, or inferred return :t:`type` for a :t:`closure expression` other than an :t:`async closure expression`, or against the fresh inner :std:`core::future::Future` output :t:`type variable` for an :t:`async closure expression` (see :p:`fls_ipWTrhF4xakC` and :p:`fls_U46IXItEKMCB`).

* :dp:`fls_r11shke69uu6`
  To check compatibility of the :t:`[return expression]s` (each using its :t:`operand`, or the :t:`unit type` if omitted) and :t:`function body` of a :t:`function` sequentially in program order against the function's declared :t:`return type` (or the :t:`unit type` if omitted, see :p:`fls_EqJb3Jl3vK8K`), without widening or replacing that :t:`return type`.

:dp:`fls_ky7ykpufb95t`
:t:`Least upper bound coercion` considers a set of source :t:`[type]s` ``T1``,
``T2``, ``...``, ``TN`` and target :t:`type` ``U``. The target :t:`type` is
obtained as follows:

#. :dp:`fls_8kvme0u4u8r6`
   Initialize target :t:`type` ``U`` as follows: for an :t:`if expression`, an :t:`if let expression`, or a :t:`match expression`, initialize ``U`` to the branch or arm :t:`expected type` determined once by :p:`fls_0HHC1iOk5dwz`, :p:`fls_QZWTS0Giy3I3`, or :p:`fls_F999gqcBfff9`, or, if that :t:`expected type` was absent or withheld, to a new :t:`global type variable` (even if the withheld :t:`type variable` is resolved while the branches or arms are inferred), inferring each branch or :t:`match arm body` with that fixed branch or arm :t:`expected type` (if any) while checking each completed source against the current ``U`` via the steps below without an independent requirement to coerce that completed source to that branch or arm :t:`expected type`; for an :t:`error propagation expression` (see :p:`fls_r4pr2joa4z70`), after inferring its :t:`operand` independently without forwarding the outer :t:`expected type`, determine the target :t:`expected type` once from the :t:`expected type` of the :t:`error propagation expression` as in a :t:`match expression` (:p:`fls_F999gqcBfff9`, using it if known and not an unresolved :t:`type variable`, or withholding it otherwise), initialize ``U`` to that :t:`expected type` if usable or otherwise to a new :t:`global type variable` (even when :std:`core::ops::Try::Output` is concretely the :t:`never type`), and check the early-return :t:`never type` branch followed by :std:`core::ops::Try::Output` against ``U`` via the steps below; for an :t:`array expression` using an :t:`array element constructor`, determine the initial :t:`operand` :t:`expected type` ``E`` once prior to inferring its :t:`[operand]s` as the :t:`element type` of the :t:`expected type` if that :t:`element type` is known and is not an unresolved :t:`type variable` (or otherwise a new :t:`global type variable`, even if a withheld outer :t:`type variable` is resolved while the :t:`[operand]s` are inferred), initialize ``U`` to ``E``, and infer each element :t:`operand` sequentially in program order supplying ``E`` as its contextual :t:`expected type` (retaining ``E`` and any bindings of ``E`` established by earlier :t:`[operand]s` even if ``U`` is later replaced via :p:`fls_sr8d5har4s03`, :p:`fls_92pwnd1xbp5r`, or :p:`fls_1avkqd9aihm2`, and checking each completed :t:`operand` against the current ``U`` via the steps below without an independent requirement to coerce that completed :t:`operand` to ``E``; see :p:`fls_0eATa6RtDNtA`); for an :t:`infinite loop expression` or a :t:`labeled block expression`, determine the initial :t:`operand` :t:`expected type` ``E`` once prior to inferring its :t:`loop body` as the :t:`expected type` if one is known from the surrounding context (including an unresolved :t:`type variable`), or otherwise as a new :t:`global type variable`, initialize ``U`` to ``E``, and infer the :t:`operand` (if any) of each associated :t:`break expression` in program order supplying ``E`` as its contextual :t:`expected type` (retaining ``E`` and any bindings of ``E`` established by earlier sources or surrounding :t:`type inference` even if ``U`` is later replaced via :p:`fls_sr8d5har4s03`, :p:`fls_92pwnd1xbp5r`, or :p:`fls_1avkqd9aihm2`, and checking each completed source against the current ``U`` via the steps below without an independent requirement to coerce that completed source to ``E``), whereas for a :t:`labeled block expression` with an associated :t:`break expression`, if it has a fallthrough :t:`tail expression`, infer that :t:`tail expression` supplying the incoming :t:`expected type` (if any) of the :t:`labeled block expression` as its contextual :t:`expected type` rather than ``E`` and check it against the current ``U`` via the steps below without an independent requirement to coerce that completed :t:`tail expression` to that incoming :t:`expected type`, and if it lacks a :t:`tail expression` and its :t:`loop body` does not :t:`diverge <diverging expression>`, check the :t:`unit type` as the final source against the current ``U`` via the steps below (no additional source is checked when its :t:`loop body` :t:`diverges <diverging expression>`); the resulting target :t:`type` ``U`` of the :t:`infinite loop expression` or :t:`labeled block expression` is then related to any incoming :t:`expected type` per :p:`fls_J6ydUCCJp1Sn` (so when the incoming :t:`expected type` was an unresolved :t:`type variable` bound via ``E`` to an earlier source's narrower :t:`type`, replacing ``U`` via :p:`fls_sr8d5har4s03`, :p:`fls_92pwnd1xbp5r`, or :p:`fls_1avkqd9aihm2` fails when relating the widened ``U`` back to that incoming :t:`expected type`, whereas when no incoming :t:`expected type` was supplied, widening ``U`` succeeds); for a :t:`closure expression` other than an :t:`async closure expression` with multiple :t:`[return expression]s` (:p:`fls_yoreux8tn65x`), initialize ``U`` to the closure's deduced, declared, or inferred return :t:`type` (see :p:`fls_ipWTrhF4xakC` and :p:`fls_U46IXItEKMCB`), for an :t:`async closure expression` with multiple :t:`[return expression]s` (:p:`fls_yoreux8tn65x`), initialize ``U`` to the fresh inner :std:`core::future::Future` output :t:`type variable` from :p:`fls_ipWTrhF4xakC` (which is unified with the declared or deduced inner output :t:`type` if any only after inferring the inner asynchronous body), and for a :t:`function` with multiple :t:`[return expression]s` (:p:`fls_r11shke69uu6`), initialize ``U`` to the function's :t:`return type` (see :p:`fls_EqJb3Jl3vK8K`), coercing each return :t:`operand` (or the :t:`unit type` if omitted) and body sequentially in program order into ``U`` without widening or replacing ``U`` via :p:`fls_sr8d5har4s03`, :p:`fls_92pwnd1xbp5r`, or :p:`fls_1avkqd9aihm2`.

#. :dp:`fls_rl9yrdfwnu03`
   For each current source :t:`type` ``TC`` in the inclusive range ``T1`` to
   ``TN``

   #. :dp:`fls_iqtmhn8flws7`
      If ``TC`` can be coerced to ``U`` (where, when ``U`` is an unresolved :t:`global type variable` or :t:`diverging type variable`, this makes ``U`` a :t:`diverging type variable` if ``TC`` is the :t:`never type` per :p:`fls_nqb89it2e5jf` or otherwise determines ``U`` from ``TC`` up to :t:`subtyping` by introducing fresh :t:`[lifetime variable]s` for variant non-higher-ranked :t:`[lifetime]s` while preserving any higher-ranked :t:`[lifetime]s`, and where, for any source :t:`type` after ``T1``, coercing a bare :t:`function pointer type` or :t:`function item type` ``TC`` directly to a bare :t:`function pointer type` ``U`` does not instantiate differing higher-ranked :t:`[lifetime]s`, whereas ``T1`` itself and any source :t:`expression` already coerced to ``U`` inside an enclosing :t:`block expression` may instantiate them via ordinary single-source :t:`type coercion`), then continue with the next source :t:`type`.

   #. :dp:`fls_sr8d5har4s03`
      Otherwise, for any source :t:`type` after ``T1`` and except in the scenarios of :p:`fls_yoreux8tn65x` and :p:`fls_r11shke69uu6`, if ``U`` can be coerced to ``TC`` without relying solely on :t:`subtyping` to instantiate differing higher-ranked :t:`[lifetime]s` (including within :t:`[function pointer type]s`, :t:`[trait object type]s`, or compound :t:`[type]s` containing them) and without instantiating differing higher-ranked :t:`[lifetime]s` when coercing a bare :t:`function pointer type` or :t:`function item type` directly to a bare :t:`function pointer type`, make ``TC`` the target :t:`type` ``U``.

   #. :dp:`fls_92pwnd1xbp5r`
      Otherwise, for any source :t:`type` after ``T1`` and except in the scenarios of :p:`fls_yoreux8tn65x` and :p:`fls_r11shke69uu6`, if ``TC`` and ``U`` are non-capturing :t:`[closure type]s` other than :t:`[async closure type]s`, :t:`[function item type]s`, :t:`[function pointer type]s`, or a combination of those :t:`[type]s`, and a common :t:`function pointer type` ``P`` exists that both ``TC`` and ``U`` can coerce to (subject to the restriction that if either ``TC`` or ``U`` is already a :t:`function pointer type`, differing higher-ranked :t:`[lifetime]s` are not instantiated in either direction, and if neither ``TC`` nor ``U`` is a :t:`function pointer type`, ``P`` preserves the higher-ranked :t:`[lifetime]s` of ``U`` rather than instantiating them to match ``TC``), make ``P`` the target :t:`type` ``U``.

   #. :dp:`fls_1avkqd9aihm2`
      Otherwise, for any source :t:`type` after ``T1`` and except in the scenarios of :p:`fls_yoreux8tn65x` and :p:`fls_r11shke69uu6`, if a common :t:`type` ``W`` exists either (a) as a mutual supertype of ``U`` and ``TC`` via :t:`subtyping` alone (varying :t:`[lifetime]s` according to :t:`variance`, without generalizing or instantiating differing higher-ranked :t:`[lifetime]s`, including within :t:`[function pointer type]s`, :t:`[trait object type]s`, or compound :t:`[type]s` containing them), or (b) by generalizing variant non-higher-ranked :t:`[lifetime]s` of one of ``U`` or ``TC`` where that :t:`type` is a :t:`subtype` of ``W`` and the other :t:`type` can undergo a non-subtyping :t:`type coercion` to ``W`` (other than coercing a bare :t:`function pointer type` or :t:`function item type` directly to a bare :t:`function pointer type` with differing higher-ranked :t:`[lifetime]s`), make ``W`` the target :t:`type` ``U``; this step never synthesizes a third target :t:`type` ``W`` by separately applying non-subtyping :t:`[type coercion]s` to both ``U`` and ``TC`` (such as a common :t:`slice type` reference, :t:`trait object type`, :t:`supertrait` object :t:`type`, or :t:`immutable raw pointer type`).

   #. :dp:`fls_bWHQIL4DSN4S`
      Otherwise, the :t:`least upper bound coercion` fails with a static error (after normal :t:`type inference` and :t:`obligation` deferral if ``TC`` or ``U`` is not yet sufficiently resolved).

   #. :dp:`fls_ju4ypa5ysga0`
      Continue with the next source :t:`type`; every source :t:`type` ``T1``, ``...``, ``TN`` must be coercible to the resulting common target :t:`type` ``U`` (or else a static error occurs).


.. _fls_wsfw8xF3vniL:

Structural Equality
~~~~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_uVTpA7gbLCYX`
A :t:`type` is :t:`structurally equal` when its :t:`[value]s` can be compared
for equality by structure.

:dp:`fls_2DZAP6JJjJ9h`
The following :t:`[type]s` are :t:`structurally equal`:

* :dp:`fls_emcNJzl2tHSA`
  :c:`bool`, :c:`char`, :t:`[function pointer type]s`, :t:`[integer type]s`, the :t:`never type`, :c:`str`, and :t:`[raw pointer type]s`.

* :dp:`fls_HpWSAfaTA1Dz`
  An :t:`abstract data type`, if it implements the
  :std:`core::cmp::Eq` and :std:`core::cmp::PartialEq` :t:`[trait]s` using
  :t:`[derive macro]s` :std:`core::cmp::Eq` and :std:`core::cmp::PartialEq`.

* :dp:`fls_5RcnETrW6f9m`
  :t:`[Array type]s` and :t:`[slice type]s`, if the :t:`[element type]` is
  :t:`structurally equal`.

* :dp:`fls_jMeWhn4sNTPF`
  :t:`[Reference type]s`, if their inner :t:`type` is :t:`structurally equal`.

* :dp:`fls_hBFlaUrrhqZ6`
  :t:`[Tuple type]s`, if the :t:`[type]s` of the :t:`[tuple field]s` are
  :t:`structurally equal`.

.. _fls_omaq7psg83n3:

Interior Mutability
~~~~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_khy2e23i9o7z`
:t:`Interior mutability` is a property of :t:`[type]s` whose :t:`[value]s` can
be modified through :t:`[immutable reference]s`.

:dp:`fls_sWiU26n2xS3r`
A :t:`type` is subject to :t:`interior mutability` when it contains a
:std:`core::cell::UnsafeCell`.

.. _fls_mcxF9y5u66sZ:

Visible Emptiness
~~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_SD4yUEQ9hHa3`
:t:`Visible emptiness <visible emptiness>` is a property of :t:`[type]s` and :t:`[enum variant]s` that have no :t:`[value]s` that are fully observable.

:dp:`fls_GeoneCP5TYwf`
A :t:`visible empty type` is a :t:`type` subject to :t:`visible emptiness`.

:dp:`fls_A2W4v53ihTGx`
A :t:`visible empty enum variant` is an :t:`enum variant` subject to :t:`visible emptiness`.

:dp:`fls_AXOtKdSQR4AF`
A :t:`type` is subject to :t:`visible emptiness` as follows:

* :dp:`fls_ZfnYORORz40y`
  The :t:`type` is the :t:`never type`.

* :dp:`fls_TE2GBnZX2YFW`
  The :t:`type` is a :t:`zero-variant enum type`.

* :dp:`fls_GNFzLMH8RBUC`
  The :t:`type` is an :t:`enum type` not subject to :t:`attribute` :c:`non_exhaustive` where all :t:`[enum variant]s` are subject to :t:`visible emptiness`.

* :dp:`fls_fSNrRsgzLd0E`
  The :t:`type` is a :t:`struct type` with at least one :t:`visible <visibility>` :t:`field` whose :t:`type` is subject to :t:`visible emptiness`.

* :dp:`fls_R65LmGTvSlIm`
  The :t:`type` is a :t:`tuple type` with at least one of the contained :t:`[type]s` is subject to :t:`visible emptiness`.

* :dp:`fls_yiPv3wKYkSRl`
  The :t:`type` is an :t:`array type` with a non-zero :t:`size operand` and an :t:`element type` that is subject to :t:`visible emptiness`.

:dp:`fls_S9QL6yVF5LFI`
A :t:`enum variant` is subject to :t:`visible emptiness` when the :t:`type` of at least one of the :t:`enum variant`'s :t:`visible <visibility>` :t:`[field]s` is subject to :t:`visible emptiness`.

.. _fls_lv7w7aalpwm5:

Type Inference
~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_h8sedxew0d4u`
:t:`Type inference` is the process of automatically determining the :t:`type` of
:t:`[expression]s` and :t:`[pattern]s` within a :t:`type inference root`.

:dp:`fls_ybvrhh96fc7y`
A :t:`type inference root` is an :t:`expression` whose inner :t:`[expression]s`
and :t:`[pattern]s` are subject to :t:`type inference` independently of those
found in other :t:`[type inference root]s`.

:dp:`fls_EWBilpepaDcX`
The following :t:`[expression]s` are considered :t:`[type inference root]s`:

* :dp:`fls_NYSzcvf5nQpi`
  A :t:`constant argument`.

* :dp:`fls_htLp5J5ObgNh`
  The :t:`expression` of a :t:`constant initializer`.

* :dp:`fls_cPlCLGCcl7EK`
  The :t:`expression` of a :t:`static initializer`.

* :dp:`fls_KphY5qHev0Dc`
  The :t:`expression` of a :t:`discriminant initializer`.

* :dp:`fls_67Bf5kR5OtYW`
  The :t:`expression` of a :t:`constant parameter initializer`.

* :dp:`fls_sAS3vQpkjksr`
  The :t:`expression` of a :t:`constant argument`.

* :dp:`fls_Sowatt1V988J`
  A :t:`function body`.

* :dp:`fls_A1NVYkepoaMk`
  The :t:`size operand` of an :t:`array expression` or an :t:`array type`.

:dp:`fls_J77VeAlD8rsv`
A :t:`type inference root` imposes an :dt:`expected type` on its :t:`expression`
depending on the :t:`type inference root` as follows:

* :dp:`fls_P9uiamxA4HE3`
  The :t:`expected type` of a :t:`constant argument` or of the :t:`expression` of a :t:`constant parameter initializer` is the :t:`type` specified by the :t:`type ascription` of the related :t:`constant parameter`.

* :dp:`fls_5d4hw3gj4w4n`
  The :t:`expected type` of the :t:`expression` of a :t:`constant initializer`
  is the :t:`type` specified by the :t:`type ascription` of the related
  :t:`constant`.

* :dp:`fls_qlovdtcj1v1b`
  The :t:`expected type` of the :t:`expression` of a :t:`static initializer` is
  the :t:`type` specified by the :t:`type ascription` of the related
  :t:`static`.

* :dp:`fls_Z5gKFjZW5rRA`
  The :t:`expected type` of the :t:`expression` of a
  :t:`discriminant initializer` is determined as follows:

  * :dp:`fls_vYvumjTQH9Xg`
    If the :t:`enum type` that contains the :t:`discriminant` is subject to
    :t:`attribute` :c:`repr` that specifies a :t:`primitive representation`, the
    :t:`expected type` is the specified :t:`integer type`.

  * :dp:`fls_QaGKt99CmvF6`
    Otherwise, the :t:`expected type` is :c:`isize`.

* :dp:`fls_RJIeW597XRvS`
  The :t:`expected type` of a :t:`function body` is the :t:`return type` of the
  :t:`function`.

* :dp:`fls_veG2D64fIXvo`
  The :t:`expected type` of a :t:`size operand` of an :t:`array expression` or
  an :t:`array type` is :c:`usize`.

:dp:`fls_uvvn4usfsbhr`
A :t:`type variable` is a placeholder used during :t:`type inference` to stand
in for an undetermined :t:`type` of an :t:`expression` or a :t:`pattern`.

:dp:`fls_gDalJm1XS0mi`
A :t:`global type variable` is a :t:`type variable` that can refer to any :t:`type` and is not eligible for :t:`never type fallback`.

:dp:`fls_7ov36fpd9mwe`
An :t:`integer type variable` is a :t:`type variable` that can refer only to
:t:`[integer type]s`.

:dp:`fls_3hv3wxkhjjp1`
A :t:`floating-point type variable` is a :t:`type variable` that can refer only
to :t:`[floating-point type]s`.

:dp:`fls_bXQ63GYYDuMp`
A :t:`diverging type variable` is a :t:`type variable` that can refer to any :t:`type` and is eligible for :t:`never type fallback` as the target of a :t:`type coercion` or :t:`never type adjustment` from the :t:`never type`.

:dp:`fls_nqb89it2e5jf`
When an :t:`expression` of the :t:`never type` undergoes :t:`type coercion` or :t:`never type adjustment` to an unresolved :t:`global type variable`, that :t:`global type variable` becomes a :t:`diverging type variable` (and an existing :t:`diverging type variable` remains a :t:`diverging type variable`). Coercing or adjusting an :t:`expression` of the :t:`never type` to a non-variable :t:`type`, an :t:`integer type variable`, or a :t:`floating-point type variable` does not produce a :t:`diverging type variable`. An explicit :t:`type cast expression` whose :t:`target type` is an unresolved :t:`global type variable` does not produce a :t:`diverging type variable`.

:dp:`fls_ze7tx7mk4yb6`
:t:`Never type fallback` is the :t:`type inference` fallback that unifies an unresolved :t:`diverging type variable` with the :t:`never type`.

:dp:`fls_JryXiKBIFvF3`
A :dt:`lifetime variable` is a placeholder used during :t:`type inference` to
stand in for an undetermined :t:`lifetime` of a :t:`type`.

:dp:`fls_rvj3XspFZ1u3`
The :t:`type inference` algorithm uses :t:`type unification` to propagate known
:t:`[type]s` of :t:`[expression]s` and :t:`[pattern]s` across the
:t:`type inference root` being inferred. In the rules detailed below, a static
error occurs when :t:`type unification` fails.

:dp:`fls_6GrNr2izovRN`
Performing :t:`type inference` may introduce a requirement that some :t:`type`
must implement a :t:`trait`, or that a :t:`type` or :t:`lifetime` must outlive
some other :t:`lifetime`. Such requirements are referred to as
:dt:`[obligation]s` and are detailed in the inference rules below.

:dp:`fls_9dSltJ6U98Fo`
If insufficient :t:`type` information is available at the time an :t:`obligation` is introduced, it may be deferred to be resolved later. Any time new :t:`type` information is derived during :t:`type inference`, except during the simultaneous fallback assignments in :p:`fls_X8kLC7JwiF0A`, :p:`fls_ZFQhOxO3jpby`, and :p:`fls_l1G52a0qqEes`, the tool attempts to resolve all outstanding :t:`[obligation]s` and propagate any resulting :t:`type` information via :t:`type unification`.

:dp:`fls_v5dWGuBKvQSJ`
When an :t:`associated type` ``<Type as Trait>::Assoc`` is referenced within a
:t:`type inference root` (either explicitly within the source code, or via the
inference rules below), an :t:`obligation` requiring that ``Type`` implements
``Trait`` is introduced.

:dp:`fls_SZgixDCAx6PQ`
:t:`Type inference` for a :t:`type inference root` proceeds as follows:

#. :dp:`fls_XYY1U9h9HlAa`
   Recursively process all :t:`[expression]s` and :t:`[statement]s` in the
   :t:`type inference root` in program order.

   #. :dp:`fls_1rnssw39aRWn`
      For each :t:`statement`, apply the :t:`statement` inference rules outlined below.

   #. :dp:`fls_aYJaZXcOVVyk`
      For each :t:`expression`, apply the :t:`expression` inference rules outlined below (including eager :t:`never type fallback` on :t:`method call expression` receivers and eager unresolved-:t:`type` checks as specified in :p:`fls_l1G52a0qqEes`).

#. :dp:`fls_X8kLC7JwiF0A`
   Determine all remaining unresolved :t:`[integer type variable]s`, :t:`[floating-point type variable]s`, and :t:`[diverging type variable]s` together before retrying outstanding :t:`[obligation]s`; for each remaining unresolved :t:`integer type variable`, perform integer type fallback by unifying it with :c:`i32`.

#. :dp:`fls_ZFQhOxO3jpby`
   For each remaining unresolved :t:`floating-point type variable` determined in :p:`fls_X8kLC7JwiF0A`, perform floating-point type fallback by unifying it with :c:`f64`.

#. :dp:`fls_l1G52a0qqEes`
   For each remaining unresolved :t:`diverging type variable` determined in :p:`fls_X8kLC7JwiF0A`, perform :t:`never type fallback` by unifying it with the :t:`never type`. Then resume resolving outstanding :t:`[obligation]s` and propagating any resulting :t:`type` information via :t:`type unification`. Earlier during step :p:`fls_XYY1U9h9HlAa`, when :t:`method resolution` for a :t:`method call expression` encounters an unresolved :t:`diverging type variable` as its :t:`receiver type` or at a :t:`dereference` step along its :t:`candidate receiver type chain`, :t:`never type fallback` is applied eagerly to unify that :t:`diverging type variable` with the :t:`never type` prior to probing :t:`[candidate method]s`, inferring :t:`[argument operand]s`, and inferring subsequent :t:`[expression]s` (whereas an unresolved :t:`global type variable` fails with a static error, and an unresolved :t:`floating-point type variable` or :t:`integer type variable` is not subjected to eager fallback, allowing trait :t:`[method]s` and outer receiver :t:`[method]s` to be probed and constrain it while inherent numeric :t:`[method]s` fail immediately with a static error). By contrast, other :t:`[expression]s` requiring a resolved :t:`operand` or receiver :t:`type` during step :p:`fls_XYY1U9h9HlAa` (such as a :t:`call expression` callee, :t:`dereference expression` :t:`operand`, :t:`field access expression` :t:`container operand`, :t:`index expression` :t:`indexed operand`, or :t:`negation expression` :t:`operand` that remains unresolved after applying any contextual :t:`expected type` hint per :p:`fls_lDkPMB5UI58B`) do not eagerly apply :t:`never type fallback` and fail with a static error when given an unresolved :t:`diverging type variable` (unlike an :t:`expression` whose :t:`type` is already the :t:`never type`).

#. :dp:`fls_Tx4Sx4Qy8y2d`
   If there are any remaining :t:`[global type variable]s` that have not been
   unified with a concrete :t:`type`, raise a static error.

#. :dp:`fls_Nbdth8N0PSRq`
   If there are any remaining :t:`[obligation]s` that do not hold or cannot be
   resolved with the available :t:`type` information, raise a static error.

:dp:`fls_hISRWZUuqE4Q`
The :t:`type inference` rules for :t:`[statement]s` are as follows:

* :dp:`fls_ygi1ACJ0RkfS`
  :t:`[Item statement]s` are not subject to :t:`type inference`.

* :dp:`fls_97Fxlv2KN6QF`
  :t:`[Expression statement]s` apply the :t:`expression` inference rules outlined below
  to the related :t:`expression`, with the :t:`expected type` set to the
  :t:`unit type` if the :t:`expression statement` lacks the character 0x3B
  (semicolon), unset otherwise.

* :dp:`fls_hzXqj6YT1mFr`
  :t:`[Let statement]s` are inferred as follows:

  #. :dp:`fls_Kv0dzoMODtdy`
     If the :t:`let statement` has a :t:`type ascription`, :t:`unify` that
     :t:`type` with the :t:`type` of the :t:`pattern`.

  #. :dp:`fls_5v6TR7oqOwFM`
     If the :t:`let statement` has a :t:`let initializer`, apply the :t:`expression` inference rules outlined below to the contained :t:`expression` as follows: if the :t:`let statement` has a :t:`type ascription` and its :t:`pattern` does not contain a :t:`reference identifier pattern` (including a :t:`shorthand deconstructor` with :t:`keyword` ``ref``, see :p:`fls_8364ueejn5y3`), set the :t:`expected type` to the :t:`type` specified by the :t:`type ascription`; otherwise, if its :t:`pattern` does not contain a :t:`reference identifier pattern`, set the :t:`expected type` to a new :t:`global type variable` ``V`` and then :t:`unify` ``V`` with the :t:`type` of the :t:`pattern`; otherwise, infer the contained :t:`expression` without an :t:`expected type` and then :t:`unify` its :t:`type` with the :t:`type` of the :t:`pattern`.

  #. :dp:`fls_Gwx0Kfx68DXL`
     If the :t:`let statement` has a :t:`let initializer` with a
     :t:`block expression`, apply the :t:`expression` inference rules outlined below to
     the contained :t:`block expression`, with the :t:`expected type` set to
     the :t:`never type`.

:dp:`fls_J6ydUCCJp1Sn`
:t:`Type inference` of :t:`[expression]s` may incorporate an :t:`expected type`, derived from the context the :t:`expression` appears in. If the :t:`expression` is a :t:`coercion site`, a :t:`coercion-propagating expression` within a :t:`coercion site`, or an :t:`expression` whose inference rule below designates a coercion target (such as a :t:`block expression` :t:`tail expression`, an :t:`array expression` :t:`operand`, a :t:`tuple expression` :t:`tuple initializer`, or a :t:`least upper bound coercion` source, including through any enclosing :t:`[parenthesized expression]s`), the :t:`type` derived via :t:`type inference` may be coerced to the :t:`expected type`, subject to the rules of :t:`type coercion`. Otherwise, if the :t:`expression` appears in a context that permits :t:`never type adjustment`, an :t:`expression` of the :t:`never type` that is read as specified in :p:`fls_wc1qtfvfekks` may undergo :t:`never type adjustment` to the :t:`expected type`. If neither :t:`type coercion` nor :t:`never type adjustment` applies, the inferred :t:`expression` :t:`type` is unified with the :t:`expected type`.

:dp:`fls_uvyirsj39de6`
:t:`Never type adjustment` is an implicit operation during :t:`type inference` that adjusts an :t:`expression` of the :t:`never type` to an :t:`expected type` in specified contexts that do not permit general :t:`[type coercion]s`.

:dp:`fls_wc1qtfvfekks`
For the purposes of :t:`type coercion` and :t:`never type adjustment` from the :t:`never type`, whether an :t:`expression` is read is determined as follows:

* :dp:`fls_yo4n1aagxb8c`
  For any :t:`expression` other than the initializer, scrutinee, and assignment :t:`value operand` :t:`[expression]s` specified in :p:`fls_carowjsmtqcg` and :p:`fls_orb859xukv0c` (and any :t:`[operand]s` reachable from such an :t:`expression` solely through enclosing :t:`[parenthesized expression]s`, which inherit the enclosing :t:`expression`'s read determination), the :t:`expression` is always read.

* :dp:`fls_carowjsmtqcg`
  For the :t:`expression` of the :t:`let initializer` of a :t:`let statement`, the :t:`subject let expression` of an :t:`if let expression` or :t:`while let loop expression`, a :t:`match arm guard scrutinee`, or the :t:`value operand` of a :t:`destructuring assignment` or an :t:`assignment expression` whose :t:`assignee operand` is an :t:`underscore expression` (or one or more :t:`[parenthesized expression]s` wrapping an :t:`underscore expression` or a destructuring assignee, following the equivalent :t:`let statement` in :p:`fls_g80a92tr2ser`), a :t:`value expression` is always read, whereas a :t:`place expression` (including a :t:`parenthesized expression` wrapping a :t:`place expression`, see :p:`fls_anzidgx02lly`) is read unless the matching :t:`pattern` does not read its :t:`place expression`. A :t:`pattern` does not read its :t:`place expression` when it is an :t:`underscore pattern`, a :t:`parenthesized pattern` whose nested :t:`pattern` does not read, or an :t:`or-pattern` with at least one alternative that does not read; all other :t:`[pattern]s` (including :t:`[identifier pattern]s` with a :t:`bound pattern`, :t:`[reference pattern]s`, :t:`[slice pattern]s`, :t:`[struct pattern]s`, :t:`[tuple pattern]s`, and :t:`[tuple struct pattern]s`, even when they contain nested :t:`[underscore pattern]s`) read their :t:`place expression`.

* :dp:`fls_orb859xukv0c`
  For the :t:`subject expression` of a :t:`match expression` with at least one :t:`match arm`, a :t:`value expression` is always read, whereas a :t:`place expression` is read only when the :t:`pattern` of every :t:`match arm matcher` (whether or not that :t:`match arm matcher` has a :t:`match arm guard`) reads its :t:`place expression` according to :p:`fls_carowjsmtqcg`.

:dp:`fls_jxzxnxcxrf2q`
The following contexts permit :t:`never type adjustment` to an :t:`expected type` when the :t:`expression` is read as specified in :p:`fls_wc1qtfvfekks`:

* :dp:`fls_xn07d9xcv98g`
  The :t:`subject expression` of an :t:`if expression`, the :t:`iteration expression` of a :t:`while loop expression`, a :t:`match arm guard operand`, a :t:`match arm guard condition operand`, and each :t:`operand` of a :t:`lazy boolean expression`, where the :t:`expected type` is :c:`bool`.

* :dp:`fls_n4r4if0juc7m`
  An :t:`expression statement` without character 0x3B (semicolon), the :t:`block expression` of an :t:`if expression` or :t:`if let expression` without an :t:`else expression`, and the :t:`loop body` of a :t:`for loop expression`, :t:`infinite loop expression`, :t:`while let loop expression`, or :t:`while loop expression`, where the :t:`expected type` is the :t:`unit type`.

* :dp:`fls_xa9425ckwlta`
  The :t:`expression` of the :t:`let initializer` of a :t:`let statement` whose :t:`pattern` does not contain a :t:`reference identifier pattern` (including a :t:`shorthand deconstructor` with :t:`keyword` ``ref``, see :p:`fls_8364ueejn5y3`).

* :dp:`fls_58wzn27p13dg`
  The :t:`subject expression` of a :t:`match expression` with at least one :t:`match arm`, the :t:`subject let expression` of an :t:`if let expression` or :t:`while let loop expression`, and a :t:`match arm guard scrutinee`, provided no associated :t:`pattern` (for a :t:`match expression`, no :t:`pattern` of any :t:`match arm matcher`) contains a :t:`reference identifier pattern` (including a :t:`shorthand deconstructor` with :t:`keyword` ``ref``, see :p:`fls_8364ueejn5y3`).

:dp:`fls_FSQqHs8T4bUx`
The :t:`type inference` rules for :t:`[expression]s` are as follows:

* :dp:`fls_0HHC1iOk5dwz`
  An :t:`if expression` is inferred by inferring its :t:`subject expression` with an :t:`expected type` of :c:`bool`. If the :t:`if expression` has an :t:`else expression`, determine the branch :t:`expected type` once from the :t:`expected type` of the :t:`if expression` (using it if known and not an unresolved :t:`type variable`, or withholding it otherwise), infer its :t:`block expression` with that branch :t:`expected type` (if any), and apply the :t:`else expression` inference rules below with that same branch :t:`expected type`; the resulting :t:`least upper bound coercion` target :t:`type` is the :t:`type` of the :t:`if expression`, and it is related to any withheld outer :t:`expected type` only as specified in :p:`fls_J6ydUCCJp1Sn`; otherwise, when the :t:`if expression` has no :t:`else expression`, infer its :t:`block expression` with the :t:`expected type` set to the :t:`unit type`.

* :dp:`fls_QZWTS0Giy3I3`
  An :t:`if let expression` is inferred as follows: if its :t:`pattern` does not contain a :t:`reference identifier pattern`, infer its :t:`subject let expression` with the :t:`expected type` set to a new :t:`global type variable` ``V`` and then :t:`unify` ``V`` with the :t:`type` of its :t:`pattern`; otherwise, infer its :t:`subject let expression` without an :t:`expected type` and then :t:`unify` its :t:`type` with the :t:`type` of its :t:`pattern`. If the :t:`if let expression` has an :t:`else expression`, determine the branch :t:`expected type` once from the :t:`expected type` of the :t:`if let expression` (using it if known and not an unresolved :t:`type variable`, or withholding it otherwise), infer its :t:`block expression` with that branch :t:`expected type` (if any), and apply the :t:`else expression` inference rules below with that same branch :t:`expected type`; the resulting :t:`least upper bound coercion` target :t:`type` is the :t:`type` of the :t:`if let expression`, and it is related to any withheld outer :t:`expected type` only as specified in :p:`fls_J6ydUCCJp1Sn`; otherwise, when the :t:`if let expression` has no :t:`else expression`, infer its :t:`block expression` with the :t:`expected type` set to the :t:`unit type`.

* :dp:`fls_KJsIu1lgVZxP`
  An :t:`else expression` that is part of an :t:`if expression` or
  :t:`if let expression` is inferred as follows:

  * :dp:`fls_KRQxdSav1KBA`
    If the :t:`else expression` has a :t:`block expression`, infer the :t:`block expression` with the branch :t:`expected type` determined by the enclosing :t:`if expression` or :t:`if let expression` (if any, withholding any unresolved outer :t:`type variable`), and combine its :t:`type` with the :t:`type` of the original :t:`block expression` using :t:`least upper bound coercion` (with target :t:`type` initialized per :p:`fls_8kvme0u4u8r6`).

  * :dp:`fls_Mcpwyvz47SoG`
    If the :t:`else expression` has an :t:`if expression`, infer that nested :t:`if expression` with the branch :t:`expected type` determined by the original :t:`if expression` or :t:`if let expression` (if any, withholding any unresolved outer :t:`type variable`), and combine its :t:`type` with the :t:`type` of the original :t:`block expression` using :t:`least upper bound coercion` (with target :t:`type` initialized per :p:`fls_8kvme0u4u8r6`).

  * :dp:`fls_34AQ9g7xhdUj`
    Otherwise, the :t:`else expression` has an :t:`if let expression`. Infer that nested :t:`if let expression` with the branch :t:`expected type` determined by the original :t:`if expression` or :t:`if let expression` (if any, withholding any unresolved outer :t:`type variable`), and combine its :t:`type` with the :t:`type` of the original :t:`block expression` using :t:`least upper bound coercion` (with target :t:`type` initialized per :p:`fls_8kvme0u4u8r6`).

* :dp:`fls_4ZT35povCL04`
  A :t:`match expression` is inferred as follows:

  #. :dp:`fls_62OcWZaVN9hh`
     If the :t:`match expression` has at least one :t:`match arm` and no :t:`pattern` of any :t:`match arm matcher` contains a :t:`reference identifier pattern`, infer the :t:`subject expression` with the :t:`expected type` set to a new :t:`global type variable` ``V``, and then :t:`unify` ``V`` with the :t:`[type]s` of the :t:`[pattern]s` of every :t:`match arm matcher`; otherwise, infer the :t:`subject expression` without an :t:`expected type`, and then :t:`unify` its :t:`type` with the :t:`[type]s` of the :t:`[pattern]s` of every :t:`match arm matcher` (if any).

  #. :dp:`fls_st9onPgDrc8y`
     Infer each :t:`match arm guard operand` and each
     :t:`match arm guard condition operand` with :t:`expected type` :c:`bool`.

  #. :dp:`fls_vQ3tHg9XmDkF`
     For each :t:`match arm guard let pattern`, if its :t:`pattern` does not contain a :t:`reference identifier pattern`, infer its :t:`match arm guard scrutinee` with the :t:`expected type` set to a new :t:`global type variable` ``V`` and then :t:`unify` ``V`` with the :t:`type` of that :t:`pattern`; otherwise, infer its :t:`match arm guard scrutinee` without an :t:`expected type` and then :t:`unify` its :t:`type` with the :t:`type` of that :t:`pattern`.

  #. :dp:`fls_F999gqcBfff9`
     If the :t:`match expression` has at least one :t:`match arm`, determine the arm :t:`expected type` once from the :t:`expected type` of the :t:`match expression` as known after inferring its :t:`subject expression` and prior to inferring any :t:`[match arm guard]s` or :t:`match arm bodies <match arm body>` (using it if known and not an unresolved :t:`type variable`, or withholding it otherwise), infer the :t:`match arm body` of every :t:`match arm` with that arm :t:`expected type` (if any), and combine the resulting :t:`[type]s` of all :t:`match arm bodies <match arm body>` using :t:`least upper bound coercion` (with target :t:`type` initialized per :p:`fls_8kvme0u4u8r6`); the resulting target :t:`type` is the :t:`type` of the :t:`match expression`, and it is related to any withheld outer :t:`expected type` only as specified in :p:`fls_J6ydUCCJp1Sn`.

* :dp:`fls_Esa4ST7lLp8T`
  A :t:`for loop expression` is inferred by unifying the :t:`type` of its
  :t:`pattern` with the :t:`type` ``<T as core::iter::IntoIterator>::Item``,
  where ``T`` is the :t:`type` of the :t:`subject expression`, and then
  inferring its :t:`loop body`.

* :dp:`fls_9GDElCkL1UbH`
  A :t:`while let loop expression` is inferred as follows: if its :t:`pattern` does not contain a :t:`reference identifier pattern`, infer its :t:`subject let expression` with the :t:`expected type` set to a new :t:`global type variable` ``V`` and then :t:`unify` ``V`` with the :t:`type` of its :t:`pattern`; otherwise, infer its :t:`subject let expression` without an :t:`expected type` and then :t:`unify` its :t:`type` with the :t:`type` of its :t:`pattern`. Then infer its :t:`loop body`.

* :dp:`fls_unq5i4uc7cbd`
  A :t:`block expression` other than an :t:`async block expression` (including a :t:`const block expression` or an :t:`unsafe block expression`), or the :t:`loop body` of a :t:`labeled block expression` without an associated :t:`break expression`, that has a :t:`tail expression` infers its :t:`tail expression` as follows: if the enclosing :t:`block expression` or :t:`labeled block expression` has an :t:`expected type` (including an unresolved :t:`type variable`), it infers its :t:`tail expression` with that :t:`expected type` as its :t:`expected type` and coercion target; otherwise, when it has no :t:`expected type`, it infers its :t:`tail expression` without an :t:`expected type` and then coerces the inferred :t:`tail expression` into a new :t:`global type variable` as the result coercion target (making that :t:`global type variable` a :t:`diverging type variable` if the inferred :t:`tail expression` has the :t:`never type`, per :p:`fls_nqb89it2e5jf`; unlike an :t:`expression` already having the :t:`never type`, such an unresolved :t:`diverging type variable` triggers eager :t:`never type fallback` during :t:`method resolution` and fails with a static error in :t:`operand` positions requiring a resolved :t:`type` during :p:`fls_XYY1U9h9HlAa`, see :p:`fls_l1G52a0qqEes`). The :t:`type` of the :t:`tail expression` that determines the :t:`type` of the :t:`block expression` (see :p:`fls_ob76y2ymdd27`) is its :t:`type` after this :t:`type coercion`. A :t:`block expression` other than an :t:`async block expression`, or a :t:`labeled block expression` without an associated :t:`break expression`, that lacks a :t:`tail expression` does not introduce a :t:`type variable` for its :t:`type` (whereas a :t:`labeled block expression` with an associated :t:`break expression` uses :t:`least upper bound coercion` per :p:`fls_97v4fnekrRXI` and :p:`fls_8kvme0u4u8r6`). For an :t:`async block expression` (whether or not it has a :t:`tail expression`), the :std:`core::future::Future` output :t:`type` is inferred like the return :t:`type` of an undeduced :t:`closure expression` without an explicit return :t:`type`: it is initialized to a new :t:`global type variable`, and each associated :t:`return expression` :t:`operand` and the contained :t:`block expression` are inferred with that :t:`type variable` as their :t:`expected type` and coercion target (see also :t:`async closure expression` in :p:`fls_ipWTrhF4xakC`).

* :dp:`fls_sitapfvw6kxk`
  A :t:`parenthesized expression` is transparent for contextual :t:`type inference`: it propagates its :t:`expected type`, if any, to its :t:`operand` without introducing a new :t:`global type variable` when no :t:`expected type` is known, and propagates permission to undergo :t:`type coercion` or :t:`never type adjustment` (including any unread-:t:`place expression` restriction from :p:`fls_wc1qtfvfekks` and any :t:`reference identifier pattern` restriction from :p:`fls_sp794uzfiofr`, :p:`fls_xa9425ckwlta`, and :p:`fls_58wzn27p13dg`) to its :t:`operand` only when the :t:`parenthesized expression` itself is permitted to coerce or adjust.

* :dp:`fls_0eATa6RtDNtA`
  An :t:`array expression` using an :t:`array element constructor` is inferred by determining an initial :t:`operand` :t:`expected type` ``E`` once prior to inferring its :t:`[operand]s` (using the :t:`element type` of the :t:`expected type` if that :t:`element type` is known and is not an unresolved :t:`type variable`, or otherwise a new :t:`global type variable`, even if a withheld outer :t:`type variable` is resolved while the :t:`[operand]s` are inferred), initializing the :t:`least upper bound coercion` target :t:`type` ``U`` to ``E``, inferring each element :t:`operand` sequentially in program order supplying ``E`` as its contextual :t:`expected type` (retaining ``E`` and any bindings of ``E`` established by earlier :t:`[operand]s` even if ``U`` is later replaced via :p:`fls_sr8d5har4s03`, :p:`fls_92pwnd1xbp5r`, or :p:`fls_1avkqd9aihm2`), and applying :t:`least upper bound coercion` (per :p:`fls_8kvme0u4u8r6`) to each completed element :t:`type` against the current ``U`` without an independent requirement to coerce the completed element to ``E``.

* :dp:`fls_icvh0qj9lmpu`
  An :t:`array expression` using an :t:`array repetition constructor` infers its :t:`repeat operand` with the :t:`element type` of the :t:`expected type` if known, or otherwise with a new :t:`global type variable` as its :t:`expected type` and coercion target, and infers its :t:`size operand` with :t:`expected type` :c:`usize`.

* :dp:`fls_54k7rylxbqlh`
  A :t:`tuple expression` infers each :t:`tuple initializer` with the corresponding :t:`tuple field` :t:`type` of the :t:`expected type` if known, or otherwise with a new :t:`global type variable` as its :t:`expected type` and coercion target.

* :dp:`fls_t0mitje0id9c`
  An :t:`index expression` is inferred by inferring its :t:`indexed operand` (selecting receiver :t:`type` ``L`` after any applicable :t:`dereference` :t:`method resolution` steps) and inferring its :t:`indexing operand` without an :t:`expected type`. If ``L`` is an :t:`array type` or :t:`slice type` and the inferred :t:`indexing operand` has :t:`type` :c:`usize` or is an unresolved :t:`integer type variable` (which is unified with :c:`usize`), the :t:`index expression` performs built-in element projection rather than overloaded :std:`core::ops::Index` indexing: no conversion to :std:`core::ops::IndexMut` is attempted for it, and its indexed :t:`place` uses ordinary place and borrow mutability rules (so outside a :t:`capturing expression`, or on a non-captured :t:`array` or :t:`slice`, a write or mutable borrow through a :t:`raw pointer type` element of a shared :t:`array type` or :t:`slice type` does not require mutable access to the array or slice, whereas for determining the :t:`capture mode` and inferred closure mutability of a :t:`capturing expression`, such a write or mutable borrow is treated as a mutable use of the captured :t:`array` or :t:`slice` :t:`place` because :t:`[capture path]s` are truncated at :t:`[index expression]s` per :p:`fls_RaONmCLH2KGM`), while propagation of a mutable-use context still continues through the built-in projection to its :t:`indexed operand` so that any inner overloaded :t:`index expression` or overloaded :t:`dereference expression` is converted. Otherwise (including range indexing of an :t:`array type` or :t:`slice type`, non-:c:`usize` indices, and indexing any other receiver :t:`type`), :t:`type inference` introduces a new :t:`global type variable` ``R`` and an :t:`obligation` ``L: core::ops::Index<R>``, applies :t:`type coercion` from the inferred :t:`indexing operand` to ``R``, and resolves the :t:`associated type` ``<L as core::ops::Index<R>>::Output``. Subsequently, for such an overloaded :t:`index expression`, when the indexed :t:`place` appears in a mutable-use context, either directly (including through enclosing :t:`[parenthesized expression]s`, as a :t:`basic assignment`, :t:`compound assignment expression`, or :t:`destructuring assignment` assignee, a mutable :t:`borrow expression` or mutable :t:`raw borrow expression`, an :t:`output register expression` or :t:`simple register expression` of an :t:`inline assembly` :t:`register argument` with :t:`direction modifier` ``out``, ``lateout``, ``inout``, or ``inlateout``, or a :t:`pattern` containing a written :t:`reference identifier pattern` with :t:`keyword` ``mut``, excluding a default :t:`by mutable reference` :t:`binding mode` acquired through automatic dereferencing during :t:`pattern matching` and excluding an ordinary read-only :t:`if let expression`, :t:`let statement`, :t:`match expression`, or :t:`while let loop expression`) or post-resolution through enclosing :t:`[field access expression]s`, :t:`[dereference expression]s` (including dereferencing a :t:`raw pointer type`), outer :t:`[index expression]s` (including built-in scalar :c:`usize` indexing of an :t:`array type` or :t:`slice type`), mutable-receiver :t:`[method call expression]s`, or an implicit mutable reborrow :t:`type coercion` to a :t:`mutable reference type` (as opposed to a :t:`shared reference type` or :t:`raw pointer type`), and only after resolving those intermediate steps (ignoring enclosing :t:`[parenthesized expression]s`, so an ambiguous :std:`core::ops::Index` whose :std:`core::ops::Index::Output` cannot be resolved still fails before outer steps can trigger conversion), conversion from :std:`core::ops::Index` to :std:`core::ops::IndexMut` with the same ``R`` is attempted: if ``L: core::ops::IndexMut<R>`` can be satisfied (a usable mutable candidate exists), the selection switches to :std:`core::ops::IndexMut` and introduces the :t:`obligation` ``L: core::ops::IndexMut<R>`` (which may resolve a still-unresolved ``R`` before fallback without retroactively supplying coercions omitted at the initial :std:`core::ops::Index` step, and requires mutable access to the indexed receiver under place and borrow mutability rules); otherwise, if ``L: core::ops::IndexMut<R>`` cannot be satisfied, the :std:`core::ops::Index` selection is retained (so a reachable mutable access to the indexed :t:`place` is diagnosed as a static error by place and borrow mutability rules, a write through a :t:`raw pointer type` obtained from a shared :std:`core::ops::Index` receiver does not fail for lack of :std:`core::ops::IndexMut`, and a diverging :t:`indexing operand` avoids a missing-:std:`core::ops::IndexMut` error only when control flow for place and borrow checking actually terminates before the indexed access, such as via an unconditional control-flow transfer, a non-returning call, or a :t:`type coercion` or :t:`never type adjustment` converting the :t:`never type` to a :t:`type` other than the :t:`never type`; an :t:`expression` of the :t:`never type` that produces its value directly at the :t:`never type` without such a conversion, including an uncoerced :t:`place expression` of the :t:`never type` or an :t:`error propagation expression` whose :std:`core::ops::Try::Output` is the :t:`never type`, does not by itself terminate control flow before the indexed access).

* :dp:`fls_r4pr2joa4z70`
  An :t:`error propagation expression` is inferred by first inferring its :t:`operand` independently without forwarding the outer :t:`expected type`, introducing the :t:`[obligation]s` requiring the :t:`operand`'s :t:`type` to implement :std:`core::ops::Try` and the return :t:`type` of the enclosing :t:`control flow boundary` to implement :std:`core::ops::FromResidual` for that residual :t:`type`, and then applying :t:`least upper bound coercion` as in a :t:`match expression` (:p:`fls_F999gqcBfff9` and :p:`fls_8kvme0u4u8r6`) using the incoming :t:`expected type` of the :t:`error propagation expression` (so when no usable :t:`expected type` is supplied, target :t:`type` ``U`` starts as a new :t:`global type variable` even when :std:`core::ops::Try::Output` is concretely the :t:`never type`) across the early-return :t:`never type` branch followed by :std:`core::ops::Try::Output`; the resulting target :t:`type` ``U`` is the :t:`type` of the :t:`error propagation expression` (so both an unresolved :std:`core::ops::Try::Output` and a concrete :std:`core::ops::Try::Output` of the :t:`never type` without a usable :t:`expected type` yield a :t:`diverging type variable` per :p:`fls_nqb89it2e5jf`, whereas non-variable compound outputs such as ``core::task::Poll<_>`` or ``core::task::Poll<!>`` leave their inner :t:`[type argument]s` unaffected), and ``U`` is related to any withheld outer :t:`expected type` only as specified in :p:`fls_J6ydUCCJp1Sn`.

* :dp:`fls_q1JZZMxqWXCk`
  A :t:`negation expression` is inferred as follows:

  #. :dp:`fls_hH58ftCxBYzm`
     Determine the :t:`trait` corresponding to the operator according to the
     following table:

     .. list-table::

       * - :dp:`fls_aiSI99pbAYqT`
         - **Operator**
         - **Trait**
       * - :dp:`fls_zRdxowO4eDMN`
         - ``!``
         - :std:`core::ops::Not`
       * - :dp:`fls_IoceMi7HfqsK`
         - ``-``
         - :std:`core::ops::Neg`

  #. :dp:`fls_lDkPMB5UI58B`
     Infer the :t:`operand` supplying the :t:`expected type` (if any) of the :t:`negation expression` as a contextual :t:`expected type` hint without an independent requirement that the :t:`operand`'s :t:`type` be coerced to or unified with that :t:`expected type` (so an :t:`operand` that consumes an :t:`expected type` hint, such as a :t:`block expression`, :t:`if expression`, :t:`if let expression`, :t:`infinite loop expression`, :t:`labeled block expression`, :t:`match expression`, :t:`error propagation expression`, :t:`struct expression`, :t:`array expression`, or :t:`tuple expression`, including through enclosing :t:`[parenthesized expression]s`, uses that hint as its contextual :t:`expected type`), yielding :t:`type` ``T``, and infer the :t:`type` of the :t:`negation expression` to be the :t:`associated type` ``<T as Trait>::Output``, where ``Trait`` is the operator :t:`trait` determined from the table above.

* :dp:`fls_JKZHF3ZDHshw`
  A :t:`bit expression` or :t:`arithmetic expression` is inferred as follows:

  #. :dp:`fls_rT6zpG3cYhaF`
     Determine the :t:`trait` corresponding to the operator according to the
     following table:

     .. list-table::

       * - :dp:`fls_UFMyHzk6ucsT`
         - **Operator**
         - **Trait**
       * - :dp:`fls_hPZmcfQiNasT`
         - ``+``
         - :std:`core::ops::Add`
       * - :dp:`fls_rgC3Iea5p9Kr`
         - ``-``
         - :std:`core::ops::Sub`
       * - :dp:`fls_5jDBPymVKzDv`
         - ``*``
         - :std:`core::ops::Mul`
       * - :dp:`fls_f21GNntBOxaz`
         - ``/``
         - :std:`core::ops::Div`
       * - :dp:`fls_NpwLzJJH9cGw`
         - ``%``
         - :std:`core::ops::Mod`
       * - :dp:`fls_56J8BlLOuvr4`
         - ``&``
         - :std:`core::ops::BitAnd`
       * - :dp:`fls_jK2pIVxOmtJ8`
         - ``|``
         - :std:`core::ops::BitOr`
       * - :dp:`fls_fjV22WcosNnt`
         - ``^``
         - :std:`core::ops::BitXor`
       * - :dp:`fls_h3OVuCdsKPhV`
         - ``<<``
         - :std:`core::ops::Shl`
       * - :dp:`fls_be2djziKJw3I`
         - ``>>``
         - :std:`core::ops::Shr`

  #. :dp:`fls_mCISAdm7sjRs`
     Infer the :t:`left operand` (yielding :t:`type` ``L``), introduce a new :t:`global type variable` ``R``, infer the :t:`type` of the :t:`expression` to be the :t:`associated type` ``<L as Trait<R>>::Output`` (which introduces the :t:`obligation` ``L: Trait<R>`` per :p:`fls_v5dWGuBKvQSJ`), where ``Trait`` is the operator :t:`trait` determined from the table above, and then infer the :t:`right operand` with ``R`` as its :t:`expected type` and coercion target.

  #. :dp:`fls_nHt0LVSiwTB3`
     If the :t:`expression` is a :t:`shift left expression` or a :t:`shift right expression`, the :t:`expected type` is an :t:`integer type`, and both ``L`` and ``R`` are :t:`[integer type]s` or :t:`[integer type variable]s`, :t:`unify` ``L`` with the :t:`expected type`.

  #. :dp:`fls_sLCBZ3vG1AWs`
     If the :t:`expression` is neither a :t:`shift left expression` nor a :t:`shift right expression`, the :t:`expected type` is a :t:`numeric type`, and both ``L`` and ``R`` are :t:`[numeric type]s`, :t:`[integer type variable]s`, or :t:`[floating-point type variable]s` (excluding :t:`[diverging type variable]s`, :t:`[global type variable]s`, and the :t:`never type`), :t:`unify` both ``L`` and ``R`` with the :t:`expected type`.

* :dp:`fls_Fv8fj9R8prUV`
  A :t:`compound assignment expression` is inferred as follows:

  #. :dp:`fls_QDWVv2nTufX7`
     Determine the :t:`trait` corresponding to the operator according to the
     following table:

     .. list-table::

       * - :dp:`fls_O2r51Xrmmj38`
         - **Operator**
         - **Trait**
       * - :dp:`fls_b96Zca6oFn82`
         - ``+=``
         - :std:`core::ops::AddAssign`
       * - :dp:`fls_07AIc06bGnZt`
         - ``-=``
         - :std:`core::ops::SubAssign`
       * - :dp:`fls_A36NBOl1FTCb`
         - ``*=``
         - :std:`core::ops::MulAssign`
       * - :dp:`fls_h3mmmIBR72kV`
         - ``/=``
         - :std:`core::ops::DivAssign`
       * - :dp:`fls_8edzBBIo7jF7`
         - ``%=``
         - :std:`core::ops::ModAssign`
       * - :dp:`fls_lUg26vFuSePP`
         - ``&=``
         - :std:`core::ops::BitAndAssign`
       * - :dp:`fls_21ay7EUUUmhx`
         - ``|=``
         - :std:`core::ops::BitOrAssign`
       * - :dp:`fls_8VgAhOgDOk0y`
         - ``^=``
         - :std:`core::ops::BitXorAssign`
       * - :dp:`fls_OVVY9CE0pGtJ`
         - ``<<=``
         - :std:`core::ops::ShlAssign`
       * - :dp:`fls_FojOvB6l3lAh`
         - ``>>=``
         - :std:`core::ops::ShrAssign`

  #. :dp:`fls_CVfHkJq1PixR`
     Infer the :t:`assigned operand` (yielding :t:`type` ``L``), introduce a new :t:`global type variable` ``R`` and an :t:`obligation` ``L: Trait<R>``, where ``Trait`` is the operator :t:`trait` determined from the table above, and then infer the :t:`modifying operand` with ``R`` as its :t:`expected type` and coercion target.

  #. :dp:`fls_0RZ7w0YqmzE3`
     The :t:`type` of the :t:`expression` is the :t:`unit type`.

* :dp:`fls_YppNCEPMYqWJ`
  A :t:`comparison expression` is inferred by inferring its :t:`left operand` (yielding :t:`type` ``L``), introducing a new :t:`global type variable` ``R`` and an :t:`obligation` ``L: core::cmp::PartialEq<R>`` (for an :t:`equals expression` or :t:`not-equals expression`) or ``L: core::cmp::PartialOrd<R>`` (for a :t:`greater-than expression`, :t:`greater-than-or-equals expression`, :t:`less-than expression`, or :t:`less-than-or-equals expression`), and then inferring its :t:`right operand` with ``R`` as its :t:`expected type` and coercion target. The :t:`type` of the :t:`expression` is :c:`bool`.

* :dp:`fls_SZmiJjI43fQL`
  A :t:`basic assignment` whose :t:`assignee operand` is a :t:`place expression` (including a :t:`parenthesized expression` wrapping a :t:`place expression`) is inferred by inferring its :t:`value operand` with the :t:`expected type` set to the :t:`type` of its :t:`assignee operand`. A :t:`destructuring assignment` (as well as an :t:`assignment expression` whose :t:`assignee operand` is an :t:`underscore expression` or one or more :t:`[parenthesized expression]s` wrapping an :t:`underscore expression` or a destructuring assignee) is inferred according to its equivalent :t:`block expression` in :p:`fls_g80a92tr2ser`, following the unread-:t:`place expression` determination of :p:`fls_carowjsmtqcg` for the equivalent :t:`let statement` and applying :t:`type coercion` independently at each resulting :t:`basic assignment` in :p:`fls_wsfhd3udt6fq`.

* :dp:`fls_ipWTrhF4xakC`
  A :t:`closure expression` other than an :t:`async closure expression` is inferred by deducing its signature from the surrounding context, unifying the deduced :t:`closure parameter` :t:`[type]s` and return :t:`type` with the user-written :t:`closure parameter` :t:`[pattern]s`, :t:`[type ascription]s`, and return :t:`type`, and then inferring each associated :t:`return expression` :t:`operand` and the :t:`closure body` as :t:`[coercion site]s` with the :t:`expected type` set to the closure's return :t:`type`. For an :t:`async closure expression`, its :t:`closure parameter` :t:`[type]s` are deduced or annotated normally (and any deduced inner :std:`core::future::Future` output :t:`type` is unified with any user-written return :t:`type`), while the inner asynchronous body's :std:`core::future::Future` output :t:`type` is initialized to a new :t:`global type variable` (used as the :t:`expected type` and non-widening coercion target for each associated :t:`return expression` :t:`operand` and the :t:`closure body` sequentially in program order per :p:`fls_yoreux8tn65x` and :p:`fls_8kvme0u4u8r6`, matching :t:`async block expression` in :p:`fls_unq5i4uc7cbd`), and that inner output :t:`type variable` is unified with the declared or deduced inner output :t:`type` (if any) only after inferring the inner asynchronous body. The closure signature is deduced as follows:

  * :dp:`fls_zgRFKbfdI6ro`
    If the :t:`expected type` is a :t:`function pointer type`, the closure
    signature is the signature of that :t:`function pointer type`.

  * :dp:`fls_z2UkZX5Qdmws`
    Otherwise, if there is a pending :t:`obligation` requiring that the :t:`expected type` implements :std:`core::ops::FnOnce` or (for an :t:`async closure expression`) :std:`core::ops::AsyncFnOnce`, or a :t:`trait` that has :std:`core::ops::FnOnce` or (for an :t:`async closure expression`) :std:`core::ops::AsyncFnOnce` as one of its :t:`[supertrait]s`, derive the closure signature from the parameters and return :t:`type` of that :std:`core::ops::FnOnce` or :std:`core::ops::AsyncFnOnce` :t:`bound` or :t:`supertrait`, except that for an :t:`async closure expression` whose pending :t:`obligation` is on :std:`core::ops::FnOnce` (or a :t:`trait` having :std:`core::ops::FnOnce` as a :t:`supertrait`) rather than :std:`core::ops::AsyncFnOnce`, this deduction applies only when the return :t:`type` of that :std:`core::ops::FnOnce` :t:`bound` or :t:`supertrait` is an unresolved :t:`type variable` ``Fut``, deriving only the :t:`closure parameter` :t:`[type]s` from that :std:`core::ops::FnOnce` :t:`bound` or :t:`supertrait` and taking the deduced inner output :t:`type` from a pending :t:`obligation` requiring ``Fut`` to implement :std:`core::future::Future` with a specified :std:`core::future::Future::Output` :t:`type` (if any, leaving the inner output :t:`type` undeduced otherwise rather than equating it to ``Fut`` itself); in all cases for an :t:`async closure expression`, the inner asynchronous body's output :t:`type variable` is unified with the declared or deduced inner output :t:`type` (if any) only after inferring the inner asynchronous body per :p:`fls_ipWTrhF4xakC`.

  * :dp:`fls_U46IXItEKMCB`
    Otherwise, the closure signature remains undeduced. No outside type information is provided: each :t:`closure parameter` without a :s:`TypeSpecification` receives a new :t:`global type variable`, and if the :t:`closure expression` lacks an explicit return :t:`type`, its return :t:`type` is initialized to a new :t:`global type variable`.

* :dp:`fls_TAJ3JJwIeDbQ`
  Other :t:`[expression]s` are inferred by applying the typing rules specified
  in the section for that :t:`expression`.

:dp:`fls_VrpaTruoBwtF`
The :t:`type` of a :t:`diverging expression` is determined by the typing rules of that :t:`expression` and its contextual :t:`type inference` rules.

.. rubric:: Examples

:dp:`fls_144cydtevzt5`
Structural :t:`never type fallback` infers ``Option<!>`` because the inner type argument is the target of a :t:`type coercion` from the :t:`never type`:

.. code-block:: rust

   pub fn structural_fallback(n: i32) {
       // The `Option` type parameter falls back to `!`, yielding `Option<!>`,
       // which implements `Default`. By contrast, `4 => Default::default(), _ => return`
       // falls back to `!` directly and fails because `!` does not implement `Default`.
       #[allow(unreachable_code)]
       match n {
           4 => Default::default(),
           _ => Some(return),
       };
   }

.. _fls_85vx1qfa061i:

Traits
------

.. rubric:: Syntax

.. syntax::

   TraitDeclaration ::=
       $$unsafe$$? $$trait$$ Name GenericParameterList? ($$:$$ SupertraitList?)? WhereClause? TraitBody

   SupertraitList ::=
       TypeBoundList

   TraitBody ::=
       $${$$
         InnerAttributeOrDoc*
         AssociatedItem*
       $$}$$

.. rubric:: Legality Rules

:dp:`fls_tani6lesan9u`
A :t:`trait` is an :t:`item` that describes an interface a :t:`type` can
implement.

:dp:`fls_PiAR1B26SoZV`
A :t:`trait body` is a :t:`construct` that encapsulates the
:t:`[associated item]s`, :t:`[inner attribute]s`, and
:t:`[inner doc comment]s` of a :t:`trait`.

:dp:`fls_Y28596CVBzDG`
Within a :t:`trait`, the :t:`type` :c:`Self` acts as a placeholder for a
:t:`type` implementing the :t:`trait`, and behaves like a :t:`type parameter`.

:dp:`fls_AdbbUZZgMEsQ`
A :t:`local trait` is a :t:`trait` that is defined in the current :t:`crate`.

:dp:`fls_I9JaKZelMiby`
A :t:`subtrait` is a :t:`trait` with a :t:`supertrait`.

:dp:`fls_CYtxPjK3zq2T`
A :t:`supertrait` is a transitive :t:`trait` that a :t:`type` must additionally
implement.

:dp:`fls_ytn5cdonytyn`
A :t:`subtrait` shall not be its own :t:`supertrait`.

:dp:`fls_vucd1u38sq7i`
A :t:`trait` of the form

.. code-block:: rust

   	trait T: Bound {}

:dp:`fls_kyr81mi01me2`
is equivalent to a :t:`where clause` of the following form:

.. code-block:: rust

   	trait T where Self: Bound {}

:dp:`fls_YynbrIceKmsJ`
An :t:`auto trait` is a :t:`trait` that is implicitly and automatically
implemented by a :t:`type` when the types of its constituent :t:`[field]s`
implement the :t:`trait`.

:dp:`fls_Bd4HwdrRuXMm`
A :t:`type` that has no :t:`[field]s` implements all :t:`[auto trait]s`.

:dp:`fls_UzfG5ic8PUIH`
If determining whether a :t:`type` ``T`` implements an :t:`auto trait`
would recursively depend on whether ``T`` implements said :t:`auto trait`, this
requirement is ignored and assumed to hold.

:dp:`fls_02D6ku4Sd6yL`
The following :t:`[trait]s` are :t:`[auto trait]s`:

* :dp:`fls_RLFIzQeAPhG6`
  :std:`core::marker::Send`

* :dp:`fls_avSxO0LEka2x`
  :std:`core::marker::Sync`

* :dp:`fls_ft8axGGOe3aL`
  :std:`core::marker::Unpin`

* :dp:`fls_M4EoT1NMyxJS`
  :std:`core::panic::UnwindSafe`

* :dp:`fls_Tir2kpKNP1KC`
  :std:`core::panic::RefUnwindSafe`

:dp:`fls_WxHiKr8BGGvz`
No other :t:`[trait]s` are :t:`[auto trait]s`.

.. rubric:: Examples

.. code-block:: rust

   trait Sequence<T> {
       fn length(&self) -> u32;
       fn element_at(&self, position: u32) -> T;
   }

:dp:`fls_mjg7yrq66hh0`
Shape is a supertrait of Circle.

.. code-block:: rust

   trait Shape {
       fn area(&self) -> f64;
   }

:dp:`fls_ydowwijzirmm`
Circle is a subtrait of Shape.

.. code-block:: rust

   trait Circle: Shape {
       fn radius(&self) -> f64;
   }

.. _fls_4ikc07mfrez5:

Object Safety
~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_lrdki56hpc3k`
A :t:`trait` is :t:`object safe` when:

* :dp:`fls_5wlltclogfkw`
  Its :t:`[supertrait]s` are :t:`object safe`, and

* :dp:`fls_droy0w5gtqaw`
  :std:`core::marker::Sized` is not a :t:`supertrait`, and

* :dp:`fls_46gd1q80c6bn`
  It lacks :t:`[associated constant]s`, and

* :dp:`fls_kwo4cknx0yat`
  Its :t:`[associated function]s` are :t:`object safe`, and

* :dp:`fls_vmLLL82EQasI`
  Its :t:`[associated type]s` specify a :std:`core::marker::Sized`
  :t:`[trait bound]` for :c:`Self` in a :t:`type bound predicate`.

:dp:`fls_uixekv82g2e5`
An :t:`associated function` is :t:`object safe` when it is either an
:t:`object safe` dispatchable :t:`function` or an :t:`object safe`
non-dispatchable :t:`function`.

:dp:`fls_72tvfoemwpyy`
A dispatchable :t:`function` is :t:`object safe` when:

* :dp:`fls_j7nb34o87l1z`
  It lacks :t:`[generic parameter]s`, and

* :dp:`fls_KNUfWkJIwegC`
  It lacks a :t:`variadic parameter`, and

* :dp:`fls_k1vc9vd8at92`
  Is a :t:`method` that does not use :c:`Self` in its :t:`function signature`
  except in the :t:`type` of its :t:`self parameter` or as the :t:`type` of a
  :t:`type bound predicate`, and

* :dp:`fls_kqylg31sm5wv`
  It lacks :t:`[type bound predicate]s` with :c:`Self` as the predicate's
  :t:`type` and :t:`[trait]s` as the predicate's :t:`[trait bound]s` other than
  :std:`core::marker::Send`, :std:`core::marker::Sync` and
  :std:`core::marker::Unpin`

:dp:`fls_aer3gaur7avp`
A :t:`function` is :t:`object safe` when it specifies a
:std:`core::marker::Sized` :t:`[trait bound]` for :c:`Self` in a
:t:`type bound predicate`.

.. _fls_jeoas4n6su4:

Trait and Lifetime Bounds
-------------------------

.. rubric:: Syntax

.. syntax::

   TypeBoundList ::=
       TypeBound ($$+$$ TypeBound)* $$+$$?

   TypeBound ::=
       LifetimeIndication
     | ParenthesizedTraitBound
     | TraitBound
     | UseCaptures

   LifetimeIndication ::=
       Lifetime
     | $$'_$$
     | $$'static$$

   LifetimeIndicationList ::=
       LifetimeIndication ($$+$$ LifetimeIndication)* $$+$$?

   ParenthesizedTraitBound ::=
       $$($$ TraitBound $$)$$

   TraitBound ::=
       ($$?$$ | ForGenericParameterList)? TypePath

   ForGenericParameterList ::=
       $$for$$ GenericParameterList

.. rubric:: Legality Rules

:dp:`fls_5g508z6c7q5f`
A :t:`bound` imposes a constraint on a :t:`generic parameter` by limiting the
set of possible :t:`[generic substitution]s`.

:dp:`fls_BqLPVaSyyXRG`
A :t:`bound` does not impose a constraint on a :t:`generic parameter` of a
:t:`type alias` unless it is an :t:`associated item`.

:dp:`fls_grby8tmmd8sb`
A :t:`lifetime bound` is a :t:`bound` that imposes a constraint on the
:t:`[lifetime]s` of :t:`[generic parameter]s`.

:dp:`fls_knut10hoz6wc`
A :dt:`trait bound` is a :t:`bound` that uses a :t:`[trait]` to impose a constraint.

:dp:`fls_sf6zg0ez9hbb`
A :s:`ForGenericParameterList` shall not specify :s:`[ConstantParameter]s` or
:s:`[TypeParameter]s`.

:dp:`fls_vujl3fblz6x2`
A :t:`higher-ranked trait bound` is a :t:`bound` that specifies an infinite
list of :t:`[bound]s` for all possible :t:`[lifetime]s` specified by the
:s:`ForGenericParameterList`.

:dp:`fls_AzuZmR9DXSQh`
An :t:`opt-out trait bound` is a :t:`trait bound` with :s:`Punctuation` ``?``
that nullifies an implicitly added :t:`trait bound`.

:dp:`fls_1Sm2Yq1Ow76f`
An :t:`outlives bound` is a :t:`trait bound` which requires that a
:t:`lifetime parameter` or :t:`type` outlives a :t:`lifetime parameter`.

:dp:`fls_tx4uspewnk7w`
:t:`Outlives bound` ``'a: 'b`` indicates that ``'a`` outlives ``'b``.

:dp:`fls_5kj8bmvb8xfc`
:t:`Outlives bound` ``T: 'a`` indicates that all :t:`[lifetime parameter]s` of
``T`` outlive ``'a``.

:dp:`fls_J9DEsd06Ttu9`
An :t:`implied bound` is a :t:`bound` that is not expressed in syntax, but is
is the byproduct of relations between :t:`[lifetime parameter]s` and
:t:`[function parameter]s`, between :t:`[lifetime parameter]s` and a
:t:`return type`, and between :t:`[lifetime parameter]s` and :t:`[field]s`.

:dp:`fls_IfHRxSasGAih`
A :t:`reference` of the form ``&'a T``, where ``'a`` is a
:t:`lifetime parameter` and ``T`` is a :t:`type`, yields :t:`implied bound`
``T: 'a``.

:dp:`fls_K8nPGP5xbLb7`
If an :t:`outlives bound` applies to the :t:`type` of a :t:`field`, then this
bound also applies to the related :t:`abstract data type` as an
:t:`implied bound`.

:dp:`fls_Uw6y5ZlaK6RY`
If an :t:`outlives bound` applies to the :t:`type` of a :t:`function parameter`
or to a :t:`return type`, then this bound also applies to the related
:t:`function` as an :t:`implied bound`.

:dp:`fls_OnyR0Wsfk7KI`
:t:`[Use capture]` :t:`[bound]s` shall only be used within :t:`[anonymous return type]s`.

.. rubric:: Examples

.. code-block:: rust

   fn draw<T: Shape>(shape: T) { ... }

.. _fls_yqcygq3y6m5j:

Lifetimes
~~~~~~~~~

.. rubric:: Syntax

.. syntax::

   Lifetime ::=
       $$'$$ (NonKeywordIdentifier | RawIdentifierKeyword)

   AttributedLifetime ::=
       OuterAttributeOrDoc* Lifetime

   AttributedLifetimeList ::=
       AttributedLifetime ($$,$$ AttributedLifetime)* $$,$$?

.. rubric:: Legality Rules

:dp:`fls_nne91at3143t`
A :t:`lifetime` specifies the expected longevity of a :t:`value`.

:dp:`fls_vbclxg9dq4yo`
A :t:`lifetime bound` shall apply to :t:`[type]s` and other :t:`[lifetime]s`.

.. rubric:: Examples

.. code-block:: rust

   &'a i32
   &'static Shape

:dp:`fls_gcszhqg6hnva`
See :p:`fls_mjg7yrq66hh0` for the declaration of ``Shape``.

.. _fls_ikfvbeewame7:

Subtyping and Variance
~~~~~~~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_atq2cltx487m`
:t:`Subtyping` is a property of :t:`[type]s`, allowing one :t:`type` to be used
where another :t:`type` is expected.

:dp:`fls_df87d44kgwcv`
:t:`Variance` is a property of :t:`[lifetime parameter]s` and
:t:`[type parameter]s` that describes the circumstances under which a
:t:`generic type` is a :t:`subtype` of an instantiation of itself with
different :t:`[generic argument]s`.

:dp:`fls_7ex941yysuhq`
A :t:`type` is its own :t:`subtype`.

:dp:`fls_7qud6i05ze2`
``F<T>`` is said to be

* :dp:`fls_wpm0p0gtctvi`
  :dt:`Covariant` over ``T``, when ``T`` being a :t:`subtype` of ``U`` implies
  that ``F<T>`` is a :t:`subtype` of ``F<U>``, or

* :dp:`fls_3rfs58i2kg6l`
  :dt:`Contravariant` over ``T``, when ``T`` being a :t:`subtype` of ``U``
  implies that ``F<U>`` is a :t:`subtype` of ``F<T>``, or

* :dp:`fls_kbo3e3bosr0m`
  :dt:`Invariant` over ``T``.

:dp:`fls_n36p6w2a75sm`
:t:`Variance` is determined as follows:

.. list-table::

   * - :dp:`fls_xw7eo3us0ow4`
     - **Type**
     - **Variance in 'a**
     - **Variance in T**
   * - :dp:`fls_qc6jma5g9vpn`
     - ``&'a T``
     - :t:`covariant`
     - :t:`covariant`
   * - :dp:`fls_hpiiwxzg16rj`
     - ``&'a mut T``
     - :t:`covariant`
     - :t:`invariant`
   * - :dp:`fls_aspdlqluwh9w`
     - ``*const T``
     -
     - :t:`covariant`
   * - :dp:`fls_8ohuze7hqtc1`
     - ``*mut T``
     -
     - :t:`invariant`
   * - :dp:`fls_7pkqgxabojkn`
     - ``[T]``
     -
     - :t:`covariant`
   * - :dp:`fls_ln9pqd4xu5e`
     - ``[T; N]``
     -
     - :t:`covariant`
   * - :dp:`fls_z4jo3ojkcu9v`
     - ``fn() -> T``
     -
     - :t:`covariant`
   * - :dp:`fls_67w6yslr3e25`
     - ``fn(T) -> ()``
     -
     - :t:`contravariant`
   * - :dp:`fls_ojal3qytkqql`
     - ``fn(T) -> T``
     -
     - :t:`invariant`
   * - :dp:`fls_owp42z12l4lc`
     - ``core::cell::UnsafeCell<T>``
     -
     - :t:`invariant`
   * - :dp:`fls_i1vuix3gj9ej`
     - ``core::marker::PhantomData<T>``
     -
     - :t:`covariant`
   * - :dp:`fls_mlf39pl0b931`
     - ``dyn Trait<T> + 'a``
     - :t:`covariant`
     - :t:`invariant`

:dp:`fls_yknymnlsasyw`
A :t:`trait` is :t:`invariant` in all inputs, including the :c:`Self` parameter.

:dp:`fls_xkzo7nj40rbn`
:t:`[Lifetime parameter]s` and :t:`[type parameter]s` are subject to
:t:`variance`.

:dp:`fls_abn5ycx11zpm`
The :t:`variance` of a :t:`generic parameter` of an :t:`abstract data type` or
a :t:`tuple type` is determined as follows:

#. :dp:`fls_hvfyog9ygn6q`
   For each :t:`generic parameter` ``G``:

   #. :dp:`fls_mduolmcawb30`
      Initialize :t:`variance` ``V`` of the :t:`generic parameter` to ``any``.

   #. :dp:`fls_y81gmqweqc9w`
      For each :t:`field` of the :t:`abstract data type` or the
      :t:`tuple type`:

      #. :dp:`fls_etgfvgvymn8o`
         If :t:`field` :t:`type` ``T`` uses ``G``, then

         #. :dp:`fls_4kjxxrsk1igf`
            If ``V`` is ``any``, set ``V`` to the :t:`variance` of ``T`` over
            ``G``.

         #. :dp:`fls_y4zmb3vrym7p`
            Otherwise if ``V`` and the :t:`variance` of ``T`` over ``G`` differ,
            set ``V`` to :t:`invariant`.

   #. :dp:`fls_9ae3idezsths`
      It is a static error if :t:`variance` ``V`` is ``any``.

:dp:`fls_WD6uyTCziRac`
:t:`[Expression]s` and :t:`[statement]s` may impose :t:`subtyping` requirements
on their :t:`[subexpression]s`. Such requirements are applied after
:t:`type inference`, on the :t:`[inferred type]s` of the respective
:t:`[expression]s` and :t:`[pattern]s`.

:dp:`fls_xURR0owesaIE`
It is a static error if any :t:`subtyping` requirements are not met.

:dp:`fls_CvZNYIfnOUcc`
The :t:`subtyping` requirements for :t:`[statement]s` are as follows:

* :dp:`fls_xrLYQX7W9OnR`
  :t:`[Item statement]s` impose no additional :t:`subtyping` requirements.

* :dp:`fls_DWPN8DRysgMa`
  :t:`[Let statement]s` require that the :t:`type` of the :t:`expression` of the
  :t:`let initializer` (if any) is a :t:`subtype` of the :t:`type` of the
  :t:`let statement`'s :t:`pattern`.

* :dp:`fls_tOn5oKtp300J`
  :t:`[Expression statement]s` impose the :t:`subtyping` requirements for the
  contained :t:`expression`, as outlined below.

:dp:`fls_HqXTVi7gr9wR`
The :t:`subtyping` requirements for :t:`[expression]s` are as follows:

* :dp:`fls_lxfPvK7NDNlj`
  The requirements for any :t:`arithmetic expression`, :t:`bit expression`,
  :t:`comparison expression`, :t:`compound assignment expression`,
  :t:`index expression`, or :t:`negation expression` are the same requirements
  as for an explicit invocation of the corresponding operator :t:`trait`
  :t:`method`.

* :dp:`fls_awJeqcAHn5O3`
  A :t:`basic assignment` whose :t:`assignee operand` is a :t:`place expression` (including a :t:`parenthesized expression` wrapping a :t:`place expression`) requires that the :t:`type` of its :t:`value operand`, after any applicable :t:`type coercion`, is a :t:`subtype` of the :t:`type` of its :t:`assignee operand`. For a :t:`destructuring assignment` (including an :t:`assignment expression` whose :t:`assignee operand` is an :t:`underscore expression` or one or more :t:`[parenthesized expression]s` wrapping an :t:`underscore expression` or a destructuring assignee), the :t:`subtyping` requirements apply to the equivalent :t:`let statement` and each resulting :t:`basic assignment` in :p:`fls_g80a92tr2ser`.

* :dp:`fls_AD1IXzsnlwyg`
  A :t:`type cast expression` requires that the :t:`type` of its :t:`operand` is
  a :t:`subtype` of its :t:`target type`.

* :dp:`fls_p2II8E6cc9zt`
  A :t:`call expression` or :t:`method call expression` requires that the
  :t:`[type]s` of its :t:`[argument operand]s` are :t:`[subtype]s` of the
  :t:`[type]s` of the corresponding parameter.

* :dp:`fls_pN5C4FHWEWdK`
  A :t:`return expression` requires that the :t:`type` of its :t:`operand` is
  a :t:`subtype` of the :t:`return type` of the containing :t:`function` or
  :t:`closure expression`.

* :dp:`fls_RdqV0hI8h8BI`
  A :t:`break expression` requires that its :t:`break type` is a :t:`subtype` of
  the :t:`type` of the :t:`block expression` or :t:`loop expression` that the
  :t:`break expression` breaks out of.

* :dp:`fls_Uv5CcMHPX79J`
  Other :t:`[expression]s` do not impose any additional :t:`subtyping`
  requirements.

:dp:`fls_LyvV4pOG7E4l`
Any :t:`type coercion` resulting in a :t:`method` invocation imposes the same
:t:`subtyping` requirements as an explicit invocation of that :t:`method` would.

.. _fls_l9ebxrlxyawd:

Lifetime Elision
~~~~~~~~~~~~~~~~

.. rubric:: Legality Rules

:dp:`fls_9wtuclhm7yz5`
:t:`Lifetime elision` is a set of rules that automatically insert
:t:`[lifetime parameter]s` and/or :t:`[lifetime argument]s` when they are
elided in the source code.

:dp:`fls_JmP6O9zj8fkV`
A :t:`lifetime` may be elided either implicitly or explicitly.

:dp:`fls_5ZAQ9p7jQuc2`
A :t:`lifetime` is elided explicitly if it is the ``'_`` :t:`lifetime`.

:dp:`fls_YmUQ8ZiQuycp`
A :t:`lifetime` is elided implicitly if it is absent.

:dp:`fls_sIMN6Sd8xUZz`
:t:`Lifetime elision` rules are introduced by certain :t:`[construct]s` and may
be nested.

:dp:`fls_dIyisjNIx9dC`
An elided :t:`lifetime` is subject to the set of :t:`lifetime elision` rules
introduced by the innermost :t:`construct` containing the elided :t:`lifetime`.

:dp:`fls_cD0ZYi23VqWg`
It is a static error to elide a :t:`lifetime` in a position where no
:t:`lifetime elision` rules are active.

:dp:`fls_sA4Lqc5o6cX3`
:t:`[Lifetime]s` cannot be implicitly elided on :t:`[impl trait type]s`.
If no :t:`lifetime bound` is present, the :t:`impl trait type` is not considered
to be bound by any :t:`lifetime`.

.. _fls_HEtHxXBcg7JA:

Function Lifetime Elision
^^^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_lAdIRCFFlydD`
:t:`Function lifetime elision` is a form of :t:`lifetime elision` that applies
to :t:`[function]s`, :t:`[function pointer type parameter]s`, and :t:`[path]s`
that resolve to one of the :std:`core::ops::Fn`, :std:`core::ops::FnMut`, and
:std:`core::ops::FnOnce` :t:`[trait]s`.

:dp:`fls_dpudys82dhdc`
An :dt:`input lifetime` is one of the following :t:`[lifetime]s`:

* :dp:`fls_pjil71kk0r25`
  Any :t:`lifetime` related to a :t:`function parameter`, except the :t:`lifetime argument` of the :std:`core::ffi::VaList` :t:`type` of a :t:`variadic parameter`.

* :dp:`fls_1jnn9bsb71k7`
  Any :t:`lifetime` related to a :t:`function pointer type parameter`.

* :dp:`fls_2p29p1fvi182`
  Any :t:`lifetime` related to the :t:`[function parameter]s` of the
  :std:`core::ops::Fn`, :std:`core::ops::FnMut`, and :std:`core::ops::FnOnce`
  :t:`[trait]s`.

:dp:`fls_d4u3y82hdadc`
A :dt:`self input lifetime` is an :t:`input lifetime` of a :t:`self parameter`
that is a :t:`lifetime` of a :t:`reference type` whose referent is :c:`Self`.

* :dp:`fls_ks8wlufmhz6d`
  Any :t:`lifetime` related to an :t:`implementing type` and an
  :t:`implemented trait` of an :t:`implementation`.

:dp:`fls_hsg9kfyvh35m`
An :dt:`output lifetime` is one of the following :t:`[lifetime]s`:

* :dp:`fls_ofqy10q4a9jk`
  Any :t:`lifetime` related to the :t:`return type` of a :t:`function`.

* :dp:`fls_yofbo96tjppf`
  Any :t:`lifetime` related to the :t:`return type` of a
  :t:`function pointer type`.

* :dp:`fls_vf7cxiir91ps`
  Any :t:`lifetime` related to the :t:`[return type]s` of the
  :std:`core::ops::Fn`, :std:`core::ops::FnMut`, and :std:`core::ops::FnOnce`
  :t:`[trait]s`.

:dp:`fls_g56br27hq2zj`
:t:`Lifetime elision` proceeds as follows:

#. :dp:`fls_1j204m1wy333`
   Each :t:`elided` :t:`input lifetime` is a distinct :t:`lifetime parameter` in
   its related :t:`construct`.

#. :dp:`fls_6km3cbchuxr2`
   If a :t:`construct` has exactly one :t:`input lifetime`, then that
   :t:`lifetime` is assigned to all :t:`elided` :t:`[output lifetime]s`.

#. :dp:`fls_crb6m6b3cdwh`
   If a :t:`function` has a :t:`self parameter` with exactly 1
   :t:`self input lifetime`, then the :t:`lifetime` of the
   :t:`self input lifetime` is assigned to all :t:`elided`
   :t:`[output lifetime]s`.

#. :dp:`fls_ac9tdlfwp5et`
   Otherwise this is a static error.

.. rubric:: Examples

:dp:`fls_qtjc7334wzhj`
Given :t:`function` ``f`` of the form

.. code-block:: rust

   fn f <'a, 'b, T: ToCStr>(&'a mut self, args: &'b [T]) -> &'a mut Command;

:dp:`fls_vcmmkp9uruhr`
its :t:`lifetime` :t:`elided` form is

.. code-block:: rust

   fn f <T: ToCStr>(&mut self, args: &[T]) -> &mut Command;

.. _fls_u5lQkU2rS6uV:

Static Lifetime Elision
^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_l4RDXaFwnQZ6`
:t:`Static lifetime elision` is a form of :t:`lifetime elision` that applies to
the :t:`type ascription` of :t:`[constant]s` and :t:`[static]s`.

:dp:`fls_8irr97rZWfSC`
An :t:`elided` :t:`lifetime` of a :t:`reference type` or :t:`path` in the
:t:`type specification` of a :t:`constant` or :t:`static` is inferred to be the
``'static'`` lifetime.

:dp:`fls_xi86he5vvill`
The :t:`lifetime` of an :t:`associated trait constant` shall not be :t:`elided`.

.. rubric:: Examples

:dp:`fls_2GKCEI9MwMn9`
Given :t:`static` ``S`` of the form

.. code-block:: rust

   static S: &'static [&'static usize] = &[];

:dp:`fls_f3yZ31dRuTPG`
its :t:`lifetime` :t:`elided` form is

.. code-block:: rust

   static S: &[&usize] = &[];

.. _fls_XTBOhK2Yk4lA:

Trait Object Lifetime Elision
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_fuBYWRrgxlbQ`
:t:`Trait object lifetime elision` is a form of :t:`lifetime elision` that
applies to :t:`[trait object type]s`.

:dp:`fls_URl9CeIVsiWs`
An :t:`elided` :t:`lifetime` of a :t:`trait object type` is inferred as follows:

* :dp:`fls_SHhw6lYHeYyQ`
  If the :t:`trait object type` is used as the :t:`type specification` of a
  :t:`reference type`, then the :t:`lifetime` of the :t:`reference type` is the
  :t:`elided` :t:`lifetime`,

* :dp:`fls_lC2rwdPLRwaf`
  If the :t:`trait object type` is used as a :t:`generic argument` and

  * :dp:`fls_e36Hh4oJvfhv`
    if the corresponding :t:`generic parameter` has exactly one
    :t:`lifetime bound`, then the :t:`lifetime` of that :t:`bound` is the
    :t:`elided` :t:`lifetime`,

  * :dp:`fls_ptejalcnIQtm`
    Otherwise it is a static error to infer the :t:`lifetime` :t:`bound`.

* :dp:`fls_rGbdKtTijby4`
  If the :t:`trait` of the :t:`trait object type` has exactly one
  :t:`lifetime bound` specified, then the :t:`lifetime` of that :t:`bound` is
  the inferred :t:`lifetime`,

* :dp:`fls_JhmQpUoExiNZ`
  If the :t:`trait` of the :t:`trait object type` has no :t:`[lifetime bound]s`
  specified, then the :t:`elided` :t:`lifetime` is the ``'static``
  :t:`lifetime` unless it is :t:`elided` in :t:`[expression]s` where it is
  instead inferred,

* :dp:`fls_cglZigwAnASl`
  Otherwise it is a static error to infer the :t:`lifetime bound`.

.. rubric:: Examples

:dp:`fls_MipY2emZFF6d`
Given :t:`type alias` ``T`` of the form

.. code-block:: rust

   type T<'a> = &'a dyn Trait;

:dp:`fls_YPesUZqYHVUX`
its :t:`lifetime` :t:`elided` form is

.. code-block:: rust

   type T<'a> = &'a (dyn Trait + 'a);

.. _fls_ZQPv1ybdDsE1:

Impl Header Lifetime Elision
^^^^^^^^^^^^^^^^^^^^^^^^^^^^

.. rubric:: Legality Rules

:dp:`fls_FUdsmzN0T8XP`
:t:`Impl header lifetime elision` is a form of :t:`lifetime elision` that
applies to the :t:`implementing type` and :t:`implemented trait` (if any) of an
:t:`implementation`.

:dp:`fls_3p5BdLn3JbKz`
The :t:`impl header lifetime elision` rules are as follows:

* :dp:`fls_PfS5AlkN6ANl`
  Every explicitly elided :t:`lifetime` is replaced with a new
  :t:`lifetime parameter` defined on the :t:`implementation`.

* :dp:`fls_QV6zE5Mdor5E`
  An implicitly elided :t:`lifetime` of a :t:`reference` is also replaced with a
  new :t:`lifetime parameter` defined on the :t:`implementation`.

* :dp:`fls_P2V1DqrdCjCi`
  An implicitly elided :t:`lifetime` in any other :t:`type` is a static error.

.. rubric:: Examples

:dp:`fls_MBa35hfS8J9l`
Given an :t:`implementation` of the form

.. code-block:: rust

    impl Trait<&u8, Strukt<'_>> for &i32 {}

:dp:`fls_w0vwdmO8qV9j`
its :t:`lifetime` :t:`elided` form is

.. code-block:: rust

    impl<'a, 'b, 'c> Trait<&'a u8, Strukt<'b>> for &'c i32 {}

:dp:`fls_vImY3BrpNvNY`
where ``'a``, ``'b``, and ``'c`` are anonymous :t:`[lifetime parameter]s` that
cannot be named by user-written code.
