import 'package:flutter/material.dart';

class Product {
  final String name;
  final int price;
  final String description;
  final IconData icon;
  bool isFavorite;

  Product({
    required this.name,
    required this.price,
    required this.description,
    required this.icon,
    this.isFavorite = false,    
  });
}

void main() {
  runApp(const MiniCatalogApp());
}

class MiniCatalogApp extends StatelessWidget{
  const MiniCatalogApp({super.key});

  @override
  Widget build(BuildContext context){
    return MaterialApp(
      title: 'Mini Catalog',
      debugShowCheckedModeBanner: false,
      theme: ThemeData(
        colorScheme:ColorScheme.fromSeed(seedColor: Colors.indigo),
        useMaterial3: true,
      ),
      home: const CatalogHomeScreen(),
    );
  }
}

class CatalogHomeScreen extends StatefulWidget {
  const CatalogHomeScreen({super.key});

  @override
  State<CatalogHomeScreen> createState() => _CatalogHomeScreenState();
}

class _CatalogHomeScreenState extends State<CatalogHomeScreen> {
  final List<Product> products = [
    Product(
      name: 'Asus TUF A15',
      price: 12800000,
      description: 'Laptop gaming dengan performa tinggi dan desain tangguh.',
      icon: Icons.shopping_cart,
    ),
    Product(
      name: 'Samsul',
      price: 10000000,
      description: 'HP Acikiwir',
      icon: Icons.shopping_bag,
    ),
    Product(
      name: 'Mechanical Keyboard',
      price: 300000,
      description: 'Keyboard mekanik berkualitas tinggi untuk gaming.',
      icon: Icons.shopping_basket,
    ),
    Product(
      name: 'Product 3',
      price: 30,
      description: 'This is product 3',
      icon: Icons.shopping_basket,
    ),
    Product(
      name: 'Product 3',
      price: 30,
      description: 'This is product 3',
      icon: Icons.shopping_basket,
    ),
    Product(
      name: 'Product 3',
      price: 30,
      description: 'This is product 3',
      icon: Icons.shopping_basket,
    ),
    Product(
      name: 'Product 3',
      price: 30,
      description: 'This is product 3',
      icon: Icons.shopping_basket,
    ),
  ];

  @override
  Widget build(BuildContext context){
    return Scaffold(
      appBar: AppBar(
        title: const Text('Mini Catalog', 
        style: TextStyle(fontWeight: FontWeight.bold)
        ),
        centerTitle: true,
        elevation: 2,
      ),
      body: GridView.builder(
          padding: const EdgeInsets.all(12.0),
          gridDelegate: const SliverGridDelegateWithFixedCrossAxisCount(
            crossAxisCount: 2,
            mainAxisSpacing: 12.0,
            crossAxisSpacing: 12.0,
            childAspectRatio: 0.75,
          ),
          itemCount: products.length,
          itemBuilder: (context, index) {
            final product = products[index];
            return Card(
              elevation: 3,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(12.0),
              ),
              child: InkWell(
                borderRadius: BorderRadius.circular(12.0),
                onTap: ()async{
                  await Navigator.push(context,
                    MaterialPageRoute(
                      builder: (context) => ProductDetailScreen(product: product),
                    ),
                  );
                  setState(() {});
                },
                child: Padding(
                  padding: const EdgeInsets.all(10),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children:[
                      Expanded(
                        child: Container(
                          width: double.infinity,
                          decoration: BoxDecoration(
                            color: Theme.of(context).colorScheme.primaryContainer,
                            borderRadius: BorderRadius.circular(8.0),
                          ),
                          child: Icon(
                            product.icon,
                            size: 57.0,
                            color: Theme.of(context).colorScheme.onPrimaryContainer,
                          ),
                        ),
                      ),
                      const SizedBox(height: 10.0),
                      Text(
                        product.name,
                        style: const TextStyle(
                          fontSize: 16.0,
                          fontWeight: FontWeight.bold,
                        ),
                        maxLines: 1,
                        overflow: TextOverflow.ellipsis,
                      ),
                      const SizedBox(height: 4.0),
                      Text(
                        'Rp ${product.price.toString().replaceFirstMapped(RegExp(r'(\d)(?=(\d{3})+(?!\d))'), (match) => '${match.group(0)},')}',
                        style: const TextStyle(
                          fontSize: 14.0,
                          color: Colors.green,
                          fontWeight: FontWeight.w600,
                        ),
                      ),
                      const SizedBox(height: 6.0),
                      Row(
                        mainAxisAlignment: MainAxisAlignment.end,
                        children: [
                          Icon(
                            product.isFavorite ? Icons.favorite : Icons.favorite_border,
                            color: product.isFavorite ? Colors.red : Colors.grey,
                          )
                        ]
                      )
                    ]
                  )
                )
              )
            );
          },
        ),
    );
  }
}

class ProductDetailScreen extends StatefulWidget {
  final Product product;

  const ProductDetailScreen({super.key, required this.product});

  @override
  State<ProductDetailScreen> createState() => _ProductDetailScreenState();
}

class _ProductDetailScreenState extends State<ProductDetailScreen>{
  @override
  Widget build(BuildContext context){
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.product.name),
      ),
      body: SingleChildScrollView(child: Padding(
        padding: const EdgeInsets.all(16.0),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Container(
                height: 200.0,
                width: double.infinity,
                decoration: BoxDecoration(
                  color: Theme.of(context).colorScheme.primaryContainer,
                  borderRadius: BorderRadius.circular(16.0),
                ),
                child: Icon(
                  widget.product.icon,
                  size: 57.0,
                  color: Theme.of(context).colorScheme.onPrimaryContainer,
                ),
              ),
              const SizedBox(height: 20.0),
              Text(
                widget.product.name,
                style: const TextStyle(
                  fontSize: 20.0,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 8.0),
              Text(
                'Rp ${widget.product.price.toString().replaceFirstMapped(RegExp(r'(\d)(?=(\d{3})+(?!\d))'), (match) => '${match.group(0)},')}',
                style: const TextStyle(
                  fontSize: 18.0,
                  color: Colors.green,
                  fontWeight: FontWeight.w600,
                ),
              ),
              const SizedBox(height: 16.0),
              const Divider(),
              const SizedBox(height: 12.0),
              const Text(
                'Deskripsi Produk',
                style: TextStyle(
                  fontSize: 16.0,
                  fontWeight: FontWeight.bold,
                ),
              ),
              const SizedBox(height: 8.0),
              Text(
                widget.product.description,
                style: const TextStyle(
                  fontSize: 14.0,
                  color: Colors.black87,
                  height: 1.5,
                ),
              ),

              const SizedBox(height: 28.0),
              SizedBox(
                width: double.infinity,
                height: 50.0,
                child: ElevatedButton.icon(
                  style:
                  ElevatedButton.styleFrom(
                    backgroundColor: widget.product.isFavorite ? Colors.red : Colors.indigo,
                    side: BorderSide(
                      color: widget.product.isFavorite ? Colors.red : Colors.indigo,
                      width: 1.5,
                    ),
                    shape: RoundedRectangleBorder(
                      borderRadius: BorderRadius.circular(12.0),
                    ),
                  ),
                  icon: Icon(
                    widget.product.isFavorite ? Icons.favorite : Icons.favorite_border,
                  ),
                  label: Text(
                    widget.product.isFavorite ? 'Status: Favorit' : 'Status : Bukan Favorit',
                    style: const TextStyle(
                      fontSize: 16.0,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  onPressed: () {
                    setState(() {
                      widget.product.isFavorite = !widget.product.isFavorite;
                    });

                    ScaffoldMessenger.of(context).clearSnackBars();
                    ScaffoldMessenger.of(context).showSnackBar(
                      SnackBar(content: Text(widget.product.isFavorite ? '${widget.product.name} ditambahkan ke favorit' : '${widget.product.name} dihapus dari favorit'),
                      duration: const Duration(seconds: 2)
                      ),
                    );

                  },
                    
                  ),
                ),
            ],
          ),
        ),
      )
    );
  }
}