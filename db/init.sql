-- Drop if re-running locally
DROP TABLE IF EXISTS variant_facet_values;
DROP TABLE IF EXISTS facet_values;
DROP TABLE IF EXISTS facets;
DROP TABLE IF EXISTS variants;
DROP TABLE IF EXISTS products;

CREATE TABLE "public"."facets" ( 
  "id" SERIAL PRIMARY KEY,
  "facet_name" VARCHAR(250) NOT NULL,
  "facet_value" VARCHAR(250) NOT NULL,
  "variants_id" INTEGER NULL
);
CREATE TABLE "public"."products" ( 
  "id" SERIAL PRIMARY KEY,
  "product_id" VARCHAR(250) NOT NULL,
  "name" VARCHAR(250) NOT NULL,
  "brand" VARCHAR(250) NOT NULL
);
CREATE TABLE "public"."variants" ( 
  "id" SERIAL PRIMARY KEY,
  "product_id" INTEGER NOT NULL
);
ALTER TABLE "public"."facets" DISABLE TRIGGER ALL;
ALTER TABLE "public"."products" DISABLE TRIGGER ALL;
ALTER TABLE "public"."variants" DISABLE TRIGGER ALL;
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (1, 'Color', 'Black', 3);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (2, 'Color', 'Grey', 1);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (3, 'Color', 'Grey', 2);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (4, 'Size', '43', 1);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (5, 'Material', 'Leather', 3);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (6, 'Material', 'Leather', 4);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (7, 'Size', '40', 3);
INSERT INTO "public"."facets" ("id", "facet_name", "facet_value", "variants_id") VALUES (8, 'Size', '41', 4);
INSERT INTO "public"."products" ("id", "product_id", "name", "brand") VALUES (1, 'SKU-1000', 'Runner Sneaker', 'FleetFoot');
INSERT INTO "public"."products" ("id", "product_id", "name", "brand") VALUES (2, 'SKU-1001', 'Runner Sneakers', 'FleetFoot');
INSERT INTO "public"."products" ("id", "product_id", "name", "brand") VALUES (3, 'SKU-2000', 'Massive Boots', 'CottonClub');
INSERT INTO "public"."variants" ("id", "product_id") VALUES (1, 1);
INSERT INTO "public"."variants" ("id", "product_id") VALUES (2, 2);
INSERT INTO "public"."variants" ("id", "product_id") VALUES (3, 3);
INSERT INTO "public"."variants" ("id", "product_id") VALUES (4, 3);
ALTER TABLE "public"."facets" ENABLE TRIGGER ALL;
ALTER TABLE "public"."products" ENABLE TRIGGER ALL;
ALTER TABLE "public"."variants" ENABLE TRIGGER ALL;

SELECT setval('facets_id_seq', (SELECT MAX(id) FROM facets));
SELECT setval('products_id_seq', (SELECT MAX(id) FROM products));
SELECT setval('variants_id_seq', (SELECT MAX(id) FROM variants));