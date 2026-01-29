import 'package:flutter/material.dart';
import 'produit_model.dart';
import 'vendeur_page.dart';

void main(){
  runApp(const MyApp());
}

class MyApp extends StatelessWidget{
  const MyApp({super.key});

  @override
  Widget build(BuildContext context) {
    return MaterialApp(title: 'Mon App e-commerce', debugShowCheckedModeBanner: false,
    theme: ThemeData(primarySwatch: Colors.blue),
    home: const EcranCatalogue(),);
  }
}

class EcranCatalogue extends StatelessWidget{
  const EcranCatalogue({super.key});

  final List<ProduitModel> mesProduits=const[];

  @override
  Widget build(BuildContext context) {
    return Scaffold(appBar: AppBar(title: const Text("lady_tech"),
   actions: [IconButton(onPressed: (){}, icon: const Icon(Icons.shopping_cart))], ),
   body: const Center(child: Text("okay",style: TextStyle(fontSize: 18,fontWeight: FontWeight.bold),),),
   floatingActionButton: FloatingActionButton(onPressed: (){
    Navigator.push(context, MaterialPageRoute(builder: (context) => VendeurPage()),);
   },child: const Icon(Icons.add),),);

  }
  
  }