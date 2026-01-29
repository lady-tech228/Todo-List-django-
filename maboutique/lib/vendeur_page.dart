import 'package:flutter/material.dart';
import 'produit_model.dart';

class VendeurPage extends StatefulWidget{
  @override
  VendeurPageState createState() => VendeurPageState();
}

class VendeurPageState extends State<VendeurPage>{
  final nomController = TextEditingController();
  final prixController = TextEditingController();
  final paysController = TextEditingController();

  void sauvegarderProduit(){
    final nouveauproduit = ProduitModel(nom: nomController.text, prix: double.parse( prixController.text), vendeur: "vendeur connecté", image:"image" , pays: paysController.text);
    print ("produit pret à etre envoyé :${nouveauproduit.nom}");
    Navigator.pop(context);

  }
  @override
  Widget build(BuildContext context){
    return Scaffold(
      appBar:AppBar(title: Text("Ajouter un produit")),
      body: Padding(padding: EdgeInsets.all(16.0),
      child: Column(children: [TextField(controller: nomController,
      decoration: InputDecoration(labelText: "Prix"),
      keyboardType: TextInputType.number),
      TextField(controller: paysController,
      decoration: InputDecoration(labelText: "pays d'origine")),
      SizedBox(height: 20),
      ElevatedButton(onPressed: sauvegarderProduit, child: Text("Mettre en ligne"),
      style: ElevatedButton.styleFrom(minimumSize: Size(double.infinity, 50)),
      )
      ],
      ),
      ),

    );
  }
}